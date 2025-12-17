import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api';

const apiClient = axios.create({
    baseURL: API_BASE_URL,
    timeout: 30000,
    headers: {
        'Content-Type': 'application/json'
    }
});

export const createChatSession = async (customerData) => {
    const response = await apiClient.post('/chat/start', customerData);
    return response.data;
};

export const sendChatMessage = async (sessionId, message) => {
    const response = await apiClient.post('/chat/message', {
        session_id: sessionId,
        message: message
    });
    return response.data;
};

export const getLoanDetails = async (loanId) => {
    const response = await apiClient.get(`/loans/details/${loanId}`);
    return response.data;
};

export default apiClient;
