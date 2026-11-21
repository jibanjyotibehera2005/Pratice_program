
import axios from "axios";
import { useEffect, useState } from "react";

export function KeyDemo() {

    const [users, setUsers] = useState([]);
    const [msg, setMsg] = useState("");
    const [errorClass, setErrorClass] = useState("");

    const [progressWidth, setProgressWidth] = useState({ width: "0%" });
    const [progressClass, setProgressClass] = useState("progress-bar");
    const [progressMsg, setProgressMsg] = useState("");

    const [pan, setPan] = useState("");
    const [panMsg, setPanMsg] = useState("");

    // Load users from JSON file
    useEffect(() => {
        axios.get("/users.json")
            .then(response => {
                setUsers(response.data);
            })
            .catch(error => {
                console.log("Error loading users:", error);
            });
    }, []);

    // Username validation
    function handleKeyUp(e) {
        let username = e.target.value;

        let user = users.find(
            item => item.user_name === username
        );

        if (user) {
            setMsg("User Name Taken - Try Another");
            setErrorClass("text-danger");
        } else {
            setMsg("User Name Available");
            setErrorClass("text-success");
        }
    }

    // Password strength validation
    function handlePasswordChange(e) {
        let password = e.target.value;
        let strength = 0;

        if (password.length >= 5) strength += 25;
        if (/[A-Z]/.test(password)) strength += 25;
        if (/[0-9]/.test(password)) strength += 25;
        if (/[^A-Za-z0-9]/.test(password)) strength += 25;

        setProgressWidth({ width: strength + "%" });

        if (strength <= 25) {
            setProgressClass("progress-bar bg-danger");
            setProgressMsg("Weak Password");
        } else if (strength <= 50) {
            setProgressClass("progress-bar bg-warning");
            setProgressMsg("Average Password");
        } else if (strength <= 75) {
            setProgressClass("progress-bar bg-info");
            setProgressMsg("Good Password");
        } else {
            setProgressClass("progress-bar bg-success");
            setProgressMsg("Strong Password");
        }
    }

    // PAN input change
    function handlePanChange(e) {
        setPan(e.target.value.toUpperCase());
        setPanMsg("");
    }

    // PAN input focus
    function handlePanFocus() {
        setPanMsg("Enter your 10-character PAN number");
    }

    // PAN input blur
    function handlePanBlur() {
        let panPattern = /^[A-Z]{5}[0-9]{4}[A-Z]$/;

        if (panPattern.test(pan)) {
            setPanMsg("Valid PAN Number");
        } else {
            setPanMsg("Invalid PAN Number");
        }
    }

    return (
        <div className="container-fluid">
            <h1>Register New User</h1>

            <dl className="w-25">

                <dt>User Name</dt>
                <dd>
                    <input
                        className="form-control"
                        type="text"
                        onKeyUp={handleKeyUp}
                    />
                </dd>

                <dd className={errorClass}>{msg}</dd>

                <dt>Password</dt>
                <dd>
                    <input
                        onKeyUp={handlePasswordChange}
                        className="form-control"
                        type="password"
                    />
                </dd>

                <dd className="progress">
                    <div
                        style={progressWidth}
                        className={progressClass}
                    >
                        {progressMsg}
                    </div>
                </dd>

                <dt>Your PAN Number</dt>
                <dd>
                    <input
                        type="text"
                        onChange={handlePanChange}
                        onFocus={handlePanFocus}
                        onBlur={handlePanBlur}
                        value={pan}
                        className="form-control"
                    />
                </dd>

                <dd>{panMsg}</dd>

            </dl>
        </div>
    );
}
