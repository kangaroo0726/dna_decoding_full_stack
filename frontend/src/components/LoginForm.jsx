import "../Authenticator.css"

export function LoginForm({ email, setEmail, password, setPassword, onSubmit, resultMessage }) {
    return (
        <div>
            <form onSubmit={ onSubmit }>
                <input type="email" name="email" placeholder="Email" required onChange={ (event) => setEmail(event.target.value) } value={ email }></input>
                <input type="password" name="password" placeholder="Password" required onChange={ (event) => setPassword(event.target.value) } value={ password }></input>
                <button type="submit">Log In</button>
            </form>
            <textarea className="result-message" value={ resultMessage } readOnly></textarea>
        </div>
    )
}
