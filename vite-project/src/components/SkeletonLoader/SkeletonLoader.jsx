import styles from './SkeletonLoader.module.css';

export default function SkeletonLoader({ count = 1 }) {
    return (
        <>
            {Array(count).fill(0).map((_, i) => (
                <div key={i} className={styles.skeleton}>
                    <div className={styles.image}></div>
                    <div className={styles.line}></div>
                    <div className={styles.line}></div>
                </div>
            ))}
        </>
    );
}