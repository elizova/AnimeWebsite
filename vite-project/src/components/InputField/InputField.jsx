import styles from './InputField.module.css';
import {FaEye, FaEyeSlash} from "react-icons/fa";

export default function InputField({
                                       type = 'text',
                                       name,
                                       placeholder,
                                       value,
                                       onChange,
                                       error,
                                       showToggle,
                                       onToggleVisibility
                                   }) {
    return (
        <div className={styles.inputGroup}>
            <input
                type={type}
                name={name}
                placeholder={placeholder}
                value={value}
                onChange={onChange}
                className={error ? styles.errorInput : ''}
            />
            {showToggle && (
                <button
                    type="button"
                    className={styles.toggleButton}
                    onClick={onToggleVisibility}
                >
                    {type === 'password' ? <FaEyeSlash /> : <FaEye />}
                </button>
            )}
            {error && <span className={styles.error}>{error}</span>}
        </div>
    );
}