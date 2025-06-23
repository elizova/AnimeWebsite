import { useState } from 'react';
import styles from './Tabs.module.css';

export default function Tabs({ tabs }) {
    const [activeTab, setActiveTab] = useState(0);

    return (
        <div className={styles.tabsContainer}>
            <div className={styles.tabsHeader}>
                {tabs.map((tab, index) => (
                    <button
                        key={index}
                        className={`${styles.tab} ${index === activeTab ? styles.active : ''}`}
                        onClick={() => setActiveTab(index)}
                    >
                        {tab.label}
                    </button>
                ))}
            </div>
            <div className={styles.tabsContent}>
                {tabs[activeTab].content}
            </div>
        </div>
    );
}