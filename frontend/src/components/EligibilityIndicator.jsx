import React from 'react';
import styles from '../styles/chat.module.css';

const EligibilityIndicator = ({ score }) => {
    const getStatusColor = (score) => {
        if (score >= 80) return '#10B981';
        if (score >= 60) return '#F59E0B';
        return '#EF4444';
    };

    const getStatusLabel = (score) => {
        if (score >= 80) return 'Excellent';
        if (score >= 60) return 'Good';
        return 'Fair';
    };

    return (
        <div className={styles.eligibilityIndicator}>
            <div className={styles.scoreContainer}>
                <div
                    className={styles.scoreCircle}
                    style={{ borderColor: getStatusColor(score) }}
                >
                    <span className={styles.scoreValue} style={{ color: getStatusColor(score) }}>
                        {score}
                    </span>
                    <span className={styles.scoreMax}>/100</span>
                </div>
                <div className={styles.scoreDetails}>
                    <p className={styles.statusLabel}>
                        {getStatusLabel(score)}
                    </p>
                    <p className={styles.statusSubtext}>
                        Loan Eligibility Status
                    </p>
                </div>
            </div>
        </div>
    );
};

export default EligibilityIndicator;
