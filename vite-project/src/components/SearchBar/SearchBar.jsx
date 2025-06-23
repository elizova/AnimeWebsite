import styles from './SearchBar.module.css';

export default function SearchBar({
                                      placeholder = "Search anime..."
                                  }) {
    return (
        <div className={styles.searchBar}>
            <input
                type="text"
                placeholder={placeholder}
                className={styles.input}
            />
            <button className={styles.searchButton}>
                🔍
            </button>
        </div>
    );
}