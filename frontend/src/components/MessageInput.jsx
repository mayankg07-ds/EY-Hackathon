import React, { useState } from 'react';
import styles from '../styles/chat.module.css';

const MessageInput = ({ onSendMessage, disabled, placeholder }) => {
    const [inputValue, setInputValue] = useState('');

    const handleSend = () => {
        if (inputValue.trim() && !disabled) {
            onSendMessage(inputValue.trim());
            setInputValue('');
        }
    };

    const handleKeyPress = (e) => {
        if (e.key === 'Enter' && !e.shiftKey && !disabled) {
            e.preventDefault();
            handleSend();
        }
    };

    return (
        <div className={styles.inputContainer}>
            <textarea
                className={styles.input}
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                onKeyPress={handleKeyPress}
                disabled={disabled}
                placeholder={placeholder}
                rows={1}
            />
            <button
                className={styles.sendButton}
                onClick={handleSend}
                disabled={disabled || !inputValue.trim()}
            >
                ➤
            </button>
        </div>
    );
};

export default MessageInput;
