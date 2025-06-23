import AnimeCard from '../AnimeCard/AnimeCard';
import styles from './AnimeList.module.css';

export default function AnimeList({ animeList, emptyMessage = "Список пуст" }) {
    return (
        <div className={styles.list}>
            {animeList.length > 0 ? (
                animeList.map(anime => (
                    <AnimeCard
                        key={anime.id}
                        variant="list"
                        title={anime.title}
                        image={anime.image}
                        score={anime.score}
                        genres={anime.genres}
                    />
                ))
            ) : (
                <div className={styles.empty}>{emptyMessage}</div>
            )}
        </div>
    );
}