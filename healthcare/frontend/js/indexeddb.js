// IndexedDB Utility for Offline Storage
const DB_NAME = 'Healthcare_Offline_DB';
const DB_VERSION = 1;

const IndexedDBHandler = {
    open() {
        return new Promise((resolve, reject) => {
            const request = indexedDB.open(DB_NAME, DB_VERSION);

            request.onupgradeneeded = (event) => {
                const db = event.target.result;

                // Sync Queue
                if (!db.objectStoreNames.contains('sync_queue')) {
                    db.createObjectStore('sync_queue', { keyPath: 'id', autoIncrement: true });
                }

                // Caching Data (Appointments, Patients, etc.)
                if (!db.objectStoreNames.contains('cache')) {
                    db.createObjectStore('cache', { keyPath: 'key' });
                }
            };

            request.onsuccess = (event) => resolve(event.target.result);
            request.onerror = (event) => reject(event.target.error);
        });
    },

    async addToQueue(table, payload) {
        const db = await this.open();
        return new Promise((resolve, reject) => {
            const tx = db.transaction('sync_queue', 'readwrite');
            const store = tx.objectStore('sync_queue');
            store.add({
                table,
                payload,
                timestamp: new Date().toISOString()
            });
            tx.oncomplete = () => resolve();
            tx.onerror = () => reject(tx.error);
        });
    },

    async getQueue() {
        const db = await this.open();
        return new Promise((resolve, reject) => {
            const tx = db.transaction('sync_queue', 'readonly');
            const store = tx.objectStore('sync_queue');
            const request = store.getAll();
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject(request.error);
        });
    },

    async clearQueue() {
        const db = await this.open();
        const tx = db.transaction('sync_queue', 'readwrite');
        tx.objectStore('sync_queue').clear();
    },

    async saveToCache(key, data) {
        const db = await this.open();
        const tx = db.transaction('cache', 'readwrite');
        tx.objectStore('cache').put({ key, data });
    },

    async getFromCache(key) {
        const db = await this.open();
        return new Promise((resolve, reject) => {
            const tx = db.transaction('cache', 'readonly');
            const request = tx.objectStore('cache').get(key);
            request.onsuccess = () => resolve(request.result?.data);
            request.onerror = () => reject(request.error);
        });
    }
};

window.OfflineDB = IndexedDBHandler;
