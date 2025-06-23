import styles from './Button.module.css';

export default function Button({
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
            className={`${styles.button} ${color}`}
            onClick={onClick}
            style={{ color: colorMap[color] }}
        >
            {children}
        </button>
    );
}