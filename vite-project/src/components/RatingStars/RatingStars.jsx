import { useState } from 'react';
import styles from './RatingStars.module.css';

export default function RatingStars({ initialRating = 0, onRate }) {
    const [rating, setRating] = useState(initialRating);
    const [hover, setHover] = useState(0);

    return (
        <div className={styles.stars}>
            {[1, 2, 3, 4, 5].map((star) => (
                <button
                    key={star}
                    className={`${styles.star} ${star <= (hover || rating) ? styles.filled : ''}`}
                    onClick={() => {
                        setRating(star);
                        onRate?.(star);
                    }}
                    onMouseEnter={() => setHover(star)}
                    onMouseLeave={() => setHover(0)}
                >
                    ★
                </button>
            ))}
        </div>
    );
}