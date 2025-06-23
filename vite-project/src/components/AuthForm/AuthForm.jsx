import { useState } from 'react';
import InputField from '../InputField/InputField';
import HomePageButton from '../HomePageButton/HomePageButton';
import styles from './AuthForm.module.css';

export default function AuthForm({ mode = 'login', onSubmit }) {
    const [formData, setFormData] = useState({
        email: '',
        username: '',
        password: '',
        confirmPassword: ''
    });
    const [errors, setErrors] = useState({});
    const [showPassword, setShowPassword] = useState(false);
    const [showConfirmPassword, setShowConfirmPassword] = useState(false);

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({ ...prev, [name]: value }));
    };

    const validate = () => {
        const newErrors = {};

        if (mode === 'register') {
            if (formData.password.length < 8) {
                newErrors.password = 'Пароль должен содержать 8 или больше символов';
            }
            if (formData.password !== formData.confirmPassword) {
                newErrors.confirmPassword = 'Пароли должны совпадать';
            }
        }

        setErrors(newErrors);
        return Object.keys(newErrors).length === 0;
    };

    const handleSubmit = useCallback((e) => {
        e.preventDefault();
        if (validate()) {
            onSubmit(formData);
        }
    });

    return (
        <form onSubmit={handleSubmit} className={styles.form}>
            {mode === 'login' ? (
                <>
                    <InputField
                        type="text"
                        name="email"
                        placeholder="Email или логин"
                        value={formData.email}
                        onChange={handleChange}
                    />
                    <InputField
                        type={showPassword ? "text" : "password"}
                        name="password"
                        placeholder="Пароль"
                        value={formData.password}
                        onChange={handleChange}
                        showToggle
                        onToggleVisibility={() => setShowPassword(!showPassword)}
                    />
                </>
            ) : (
                <>
                    <InputField
                        type="email"
                        name="email"
                        placeholder="Email"
                        value={formData.email}
                        onChange={handleChange}
                    />
                    <InputField
                        type="text"
                        name="username"
                        placeholder="Логин"
                        value={formData.username}
                        onChange={handleChange}
                    />
                    <InputField
                        type={showPassword ? "text" : "password"}
                        name="password"
                        placeholder="Пароль"
                        value={formData.password}
                        onChange={handleChange}
                        error={errors.password}
                        showToggle
                        onToggleVisibility={() => setShowPassword(!showPassword)}
                    />
                    <InputField
                        type={showConfirmPassword ? "text" : "password"}
                        name="confirmPassword"
                        placeholder="Подтвердите пароль"
                        value={formData.confirmPassword}
                        onChange={handleChange}
                        error={errors.confirmPassword}
                        showToggle
                        onToggleVisibility={() => setShowConfirmPassword(!showConfirmPassword)}
                    />
                </>
            )}
            <HomePageButton type="submit">
                {mode === 'login' ? 'Войти' : 'Зарегистрироваться'}
            </HomePageButton>
        </form>
    );
}