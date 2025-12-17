import React from 'react';
import { motion } from 'framer-motion';
import styles from '../styles/chat.module.css';

const ChatMessage = ({ message, isAgent }) => {
    const formatTime = (dateObj) => {
        if (!dateObj) return '';
        return new Date(dateObj).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    };

    return (
        <motion.div
            className={`${styles.message} ${isAgent ? styles.agentMessage : styles.userMessage}`}
            initial={{ opacity: 0, y: 20, scale: 0.9 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            transition={{ type: "spring", stiffness: 260, damping: 20 }}
        >
            {isAgent && <span className={styles.agentLabel}>Fin.AI</span>}

            <div className={styles.messageContent}>
                <p className={styles.messageText}>{message.text}</p>
            </div>

            <span className={styles.messageTime}>
                {formatTime(message.timestamp)}
            </span>
        </motion.div>
    );
};

export default ChatMessage;
