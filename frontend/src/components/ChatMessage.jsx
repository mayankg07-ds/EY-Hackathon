import React from 'react';
import styles from '../styles/chat.module.css';

const ChatMessage = ({ message, isAgent }) => {
    const formatTimestamp = (timestamp) => {
        if (!timestamp) return '';
        const date = new Date(timestamp);
        return isNaN(date.getTime()) ? '' : date.toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit'
        });
    };

    return (
        <div className={`${styles.message} ${isAgent ? styles.agentMessage : styles.userMessage}`}>
            <div className={styles.messageContent}>
                {isAgent && <span className={styles.agentLabel}>🤖 Fin.AI</span>}
                <p className={styles.messageText}>{message.text}</p>
            </div>
            <span className={styles.messageTime}>
                {formatTimestamp(message.timestamp)}
            </span>
        </div>
    );
};

export default ChatMessage;
