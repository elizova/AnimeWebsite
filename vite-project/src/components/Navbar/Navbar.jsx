import { useState } from 'react';
import styles from './Navbar.module.css';
import Button from '../Button/Button';
import AuthModal from '../AuthModal/AuthModal';

export default function Navbar() {
    const [isAuthModalOpen, setIsAuthModalOpen] = useState(false);

    return (
        <>
            <nav className={styles.navbar}>
                <div className={styles.logo}>AniMojesh Sam?</div>
                <div className={styles.links}>
                    <a href="/" className={styles.link}>Home</a>
                    <a href="/" className={styles.link}>Top Anime</a>
                </div>
                <Button color="purple" onClick={() => setIsAuthModalOpen(true)}>Login</Button>
            </nav>
            <AuthModal
                isOpen={isAuthModalOpen}
                onClose={() => setIsAuthModalOpen(false)}
            />
        </>
    );
}