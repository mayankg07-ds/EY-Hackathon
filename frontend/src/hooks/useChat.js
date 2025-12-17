import { useState, useCallback, useEffect } from 'react';
import { createChatSession, sendChatMessage } from '../services/api';

export const useChat = () => {
    const [messages, setMessages] = useState([]);
    const [isLoading, setIsLoading] = useState(false);
    const [sessionId, setSessionId] = useState(null);
    const [eligibilityScore, setEligibilityScore] = useState(null);
    const [applicationStatus, setApplicationStatus] = useState(null);

    // Initialize chat session on mount
    useEffect(() => {
        const initializeSession = async () => {
            try {
                setIsLoading(true);
                // Simulate a small delay for better UX
                const response = await createChatSession({
                    name: 'Guest User',
                    email: 'guest@example.com',
                    phone: '+919876543210',
                    pan: 'ABCDE1234F',
                    aadhar_last_4: '1234'
                });
                setSessionId(response.session_id);
                setMessages([
                    {
                        text: response.message,
                        sender: 'agent',
                        timestamp: response.timestamp || new Date()
                    }
                ]);
            } catch (error) {
                console.error('Failed to initialize chat:', error);
                setMessages([
                    {
                        text: "Failed to connect to server. Ensure backend is running.",
                        sender: 'agent',
                        timestamp: new Date()
                    }
                ])
            } finally {
                setIsLoading(false);
            }
        };

        initializeSession();
    }, []);

    // Send message to backend
    const sendMessage = useCallback(async (currentSessionId, message) => {
        if (!currentSessionId) {
            console.error("No session ID");
            return;
        }

        // Add user message to UI immediately
        setMessages(prev => [...prev, {
            text: message,
            sender: 'user',
            timestamp: new Date()
        }]);

        setIsLoading(true);

        try {
            const response = await sendChatMessage(currentSessionId, message);

            // Add agent response
            setMessages(prev => [...prev, {
                text: response.agent_response,
                sender: 'agent',
                timestamp: new Date()
            }]);

            // Update application status if provided
            if (response.application_status) {
                // Here we can map status to eligibility score for demo purposes
                if (response.application_status === 'underwriting') {
                    setEligibilityScore(75); // Mock score when reaching underwriting
                }

                if (response.application_status === 'sanction') {
                    setEligibilityScore(85);
                    setApplicationStatus({
                        approved: true,
                        loanAmount: 500000,
                        interestRate: 10.5,
                        monthlyEMI: 12500,
                        approvalReasons: ["Good Credit Score", "Low DTI Ratio", "Verified Income"]
                    });
                }
            }
        } catch (error) {
            console.error('Failed to send message:', error);
            setMessages(prev => [...prev, {
                text: 'Sorry, I encountered an error. Please try again.',
                sender: 'agent',
                timestamp: new Date()
            }]);
        } finally {
            setIsLoading(false);
        }
    }, []);

    return {
        messages,
        sendMessage,
        isLoading,
        sessionId,
        eligibilityScore,
        applicationStatus
    };
};
