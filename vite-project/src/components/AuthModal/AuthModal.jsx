import { useState } from 'react';
import Modal from '../Modal/Modal';
import AuthForm from '../AuthForm/AuthForm';
import Tabs from '../Tabs/Tabs';
import styles from './AuthModal.module.css';

export default function AuthModal({ isOpen, onClose }) {
    const [activeTab, setActiveTab] = useState('login');

    const handleSubmit = (formData) => {
        alert(activeTab === 'login'
            ? `Вход выполнен для ${formData.email || formData.username}`
            : `Регистрация успешна для ${formData.username}`
        );
        onClose();
    };

    const tabs = [
        {
            label: "Вход",
            content: <AuthForm mode="login" onSubmit={handleSubmit} />
        },
        {
            label: "Регистрация",
            content: <AuthForm mode="register" onSubmit={handleSubmit} />
        }
    ];

    return (
        <Modal isOpen={isOpen} onClose={onClose}>
            <div className={styles.authContent}>
                <h2 className={styles.title}>Вход / Регистрация</h2>
                <Tabs tabs={tabs} />
            </div>
        </Modal>
    );
}