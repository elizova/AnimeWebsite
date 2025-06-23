import styles from './HomePageButton.module.css';

export default function HomePageButton({
                                           children,
                                           onClick,
                                           color = 'purple'
                                       }) {
    const colorMap = {
        purple: '#b5a8ff',
        pink: '#ffb3ba',
        blue: '#a8d8ff',
        yellow: '#fff3a8'
    };

    return (
        <button
            className={styles.button}
            onClick={onClick}
            style={{ backgroundColor: colorMap[color] }}
        >
            {children}
        </button>
    );
}