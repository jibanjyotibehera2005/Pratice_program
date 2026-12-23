
import { useState } from "react";
import Login from "../login/login";
import { Weather } from "../weather/weather";

export function ConditionDemo() {

    const [view, setView] = useState(null);

    function SwitchViews(e) {
        switch (e.target.name) {

            case "login":
                setView(<Login />);
                break;

            case "weather":
                setView(<Weather />);
                break;

            default:
                setView(null);
        }
    }
    return (
        <div className="container-fluid">

            <h1>Conditional Rendering</h1>

            <button
                name="login"
                onClick={SwitchViews}
                className="btn btn-primary">
                Login
            </button>

            <button
                name="weather"
                onClick={SwitchViews}
                className="btn btn-warning mx-2">
                Weather
            </button>

            <div className="mt-2">
                {view}
            </div>

        </div>
    );
}
