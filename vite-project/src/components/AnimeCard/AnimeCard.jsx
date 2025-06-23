import styles from './AnimeCard.module.css';

export default function AnimeCard({
                                      title,
                                      image,
                                      score,
                                      genres,
                                      variant = 'grid'
                                  }) {
    return (
        <div className={`${styles.card} ${styles[variant]}`}>
            {variant === 'grid' ? (
                <>
                    <img src={image} alt={title} className={styles.gridImage} />
                    <div className={styles.gridContent}>
                        <h3 className={styles.title}>{title}</h3>
                        <div className={styles.meta}>
                            <span className={styles.score}>★ {score}</span>
                            <span className={styles.genres}>{genres.join(', ')}</span>
                        </div>
                    </div>
                </>
            ) : (
                <>
                    <img src={image} alt={title} className={styles.listImage} />
                    <div className={styles.listContent}>
                        <h3 className={styles.title}>{title}</h3>
                        <div className={styles.listMeta}>
                            <span className={styles.score}>★ {score}</span>
                            <span className={styles.genres}>{genres.join(', ')}</span>
                        </div>
                    </div>
                </>
            )}
        </div>
    );
}