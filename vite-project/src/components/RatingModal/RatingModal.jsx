import Modal from '../Modal/Modal';
import RatingStars from '../RatingStars/RatingStars';
import styles from './RatingModal.module.css';
import {useState} from "react";

export default function RatingModal({ isOpen, onClose, initialRating = 0 }) {
    const [userRating, setUserRating] = useState(0);

    return (
        <Modal isOpen={isOpen} onClose={onClose}>
            <div className={styles.ratingContent}>
                <h2>Ваша оценка</h2>
                <RatingStars
                    initialRating={userRating}
                    onRate={(rating) => setUserRating(rating)}
                />
            </div>
        </Modal>
    );
}