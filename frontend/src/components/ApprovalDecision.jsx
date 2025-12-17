import React from 'react';
import styles from '../styles/chat.module.css';

const ApprovalDecision = ({
    loanAmount,
    interestRate,
    monthlyEMI,
    approvalReasons = []
}) => {
    return (
        <div className={styles.approvalCard}>
            <div className={styles.approvalStatus}>
                <span className={styles.approvalBadge}>✓ APPROVED</span>
                <span style={{ fontSize: '12px', opacity: 0.8 }}>INSTANT</span>
            </div>

            <div className={styles.loanDetails}>
                <div className={styles.detailItem}>
                    <span className={styles.detailLabel}>Amount</span>
                    <span className={styles.detailValue}>
                        ₹{(loanAmount / 100000).toFixed(2)}L
                    </span>
                </div>
                <div className={styles.detailItem}>
                    <span className={styles.detailLabel}>Rate</span>
                    <span className={styles.detailValue}>{interestRate}%</span>
                </div>
                <div className={styles.detailItem}>
                    <span className={styles.detailLabel}>EMI</span>
                    <span className={styles.detailValue}>
                        ₹{monthlyEMI?.toLocaleString()}
                    </span>
                </div>
            </div>

            <div className={styles.approvalReasons}>
                <h4>Why you were approved:</h4>
                <ul>
                    {approvalReasons.map((reason, index) => (
                        <li key={index}>✓ {reason}</li>
                    ))}
                </ul>
            </div>

            <button className={styles.downloadButton}>
                Download Sanction Letter
            </button>
        </div>
    );
};

export default ApprovalDecision;
