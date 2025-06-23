import styles from './AnimeGrid.module.css';

export default function AnimeGrid({ children }) {
    return (
        <div className={styles.grid}>
            {children}
        </div>
    );
}