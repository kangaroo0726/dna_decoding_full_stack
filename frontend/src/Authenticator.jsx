import "./App.css";
import { useState } from "react";
import { LoginForm } from "./components/LoginForm";
import { authClient } from "./auth";

function Authenticator() {
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [resultMessage, setResultMessage] = useState("");
    async function login(event) {
        event.preventDefault();
        setResultMessage("Signing in...");

    try {
        const { error } = await authClient.signIn.email({ email, password });

        if (error) {
        setResultMessage(error.message || "Login failed.");
        return;
        }

        setResultMessage("Login successful!");
    } catch (error) {
        setResultMessage(error.message || "Could not reach the auth service.");
        return;
    }
        const { data, error } = await authClient.getSession();
        const token = data?.session?.token;
        const response = await fetch(`${import.meta.env.VITE_API_URL}/private-route`, {
            headers: { Authorization: `Bearer ${token}` }
        });

        if (!response.ok) {
            const errorData = await response.json();
            setResultMessage(errorData.detail);
            return;
        }

        if (error) {
            throw error;
        }

        if (!token) {
            throw new Error("Please sign in first.");
        }
    }

    return (
        <div className="authenticator">
          <h1>Login</h1>
          <LoginForm email={ email } setEmail={ setEmail } password={ password } setPassword={ setPassword } resultMessage={ resultMessage } onSubmit={ login }/>
        </div>
      );
}

export default Authenticator;
