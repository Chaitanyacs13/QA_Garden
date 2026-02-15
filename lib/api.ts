import axios from 'axios';

const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://127.0.0.1:8005';
export const API_KEY = process.env.NEXT_PUBLIC_API_KEY || 'qa-garden-secret-key';

export const api = axios.create({
    baseURL: BACKEND_URL,
    headers: {
        'Content-Type': 'application/json',
        'X-API-Key': API_KEY,
    },
});

export const getWsUrl = (runId: string, port?: number) => {
    const url = new URL(BACKEND_URL);
    const protocol = url.protocol === 'https:' ? 'wss:' : 'ws:';
    // Force 127.0.0.1 to avoid Windows IPv6 resolution issues with "localhost"
    const hostname = '127.0.0.1';
    const finalPort = port || url.port || 8005;
    return `${protocol}//${hostname}:${finalPort}/ws/${runId}`;
};

export const getAgentUrl = (port: number) => {
    return `http://127.0.0.1:${port}`;
};

