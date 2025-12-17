import React, { useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import ChatMessage from './ChatMessage';
import MessageInput from './MessageInput';
import TypingIndicator from './TypingIndicator';
import EligibilityIndicator from './EligibilityIndicator';
import ApprovalDecision from './ApprovalDecision';
import { useChat } from '../hooks/useChat';
import styles from '../styles/chat.module.css';

const ChatInterface = () => {
    const {
        messages,
        sendMessage,
        isLoading,
        sessionId,
        eligibilityScore,
        applicationStatus
    } = useChat();

    const messagesEndRef = useRef(null);

    // Auto-scroll to latest message
    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages, isLoading]);

    // Handler for sending message
    const handleSendMessage = async (message) => {
        await sendMessage(sessionId, message);
    };

    return (
        <motion.div
            className={styles.chatContainer}
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.5 }}
        >
            {/* Header */}
            <header className={styles.header}>
                <h1>Fin.AI Loan Assistant</h1>
                <p className={styles.subtitle}>Get instant approval in 90 seconds</p>
            </header>

            {/* Eligibility Indicator (if data available) */}
            {eligibilityScore && (
                <EligibilityIndicator score={eligibilityScore} />
            )}

            {/* Messages Area */}
            <div className={styles.messagesContainer}>
                {messages.length === 0 && !isLoading && (
                    <div className={styles.emptyState}>
                        <p>👋 Welcome to Fin.AI</p>
                        <p className={styles.emptyStateSubtext}>
                            Connecting to secure server...
                        </p>
                    </div>
                )}

                {messages.map((message, index) => (
                    <ChatMessage
                        key={index}
                        message={message}
                        isAgent={message.sender === 'agent'}
                    />
                ))}

                {/* Typing Indicator */}
                {isLoading && <TypingIndicator />}

                {/* Approval Decision (if available) */}
                {applicationStatus?.approved && (
                    <ApprovalDecision
                        loanAmount={applicationStatus.loanAmount}
                        interestRate={applicationStatus.interestRate}
                        monthlyEMI={applicationStatus.monthlyEMI}
                        approvalReasons={applicationStatus.approvalReasons}
                    />
                )}

                <div ref={messagesEndRef} />
            </div>

            {/* Message Input */}
            <MessageInput
                onSendMessage={handleSendMessage}
                disabled={isLoading || !sessionId}
                placeholder={sessionId ? "Type your response..." : "Connecting..."}
            />
        </motion.div>
    );
};

export default ChatInterface;
