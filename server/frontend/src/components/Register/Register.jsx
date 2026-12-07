import React, { useState } from "react";
import "./Register.css";
import Header from "../Header/Header";
import user_icon from "../assets/person.png";
import email_icon from "../assets/email.png";
import password_icon from "../assets/password.png";

const Register = () => {
  const [userName, setUserName] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  // Send the new user's details to Django
  const register = async (e) => {
    e.preventDefault();
    const res = await fetch(window.location.origin + "/djangoapp/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userName, firstName, lastName, email, password }),
    });

    const json = await res.json();
    if (json.status) {
      sessionStorage.setItem("username", json.userName);
      sessionStorage.setItem("firstname", firstName);
      sessionStorage.setItem("lastname", lastName);
      window.location.href = window.location.origin;
    } else {
      alert("This username is already registered.");
    }
  };

  return (
    <div>
      <Header />
      <div className="register_container">
        <div className="header">Sign Up</div>
        <form onSubmit={register}>
          <div className="inputs">
            <div className="input">
              <img src={user_icon} className="img_icon" alt="Username" />
              <input type="text" name="username" placeholder="Username" className="input_field" required onChange={(e) => setUserName(e.target.value)} />
            </div>
            <div className="input">
              <img src={user_icon} className="img_icon" alt="First Name" />
              <input type="text" name="first_name" placeholder="First Name" className="input_field" required onChange={(e) => setFirstName(e.target.value)} />
            </div>
            <div className="input">
              <img src={user_icon} className="img_icon" alt="Last Name" />
              <input type="text" name="last_name" placeholder="Last Name" className="input_field" required onChange={(e) => setLastName(e.target.value)} />
            </div>
            <div className="input">
              <img src={email_icon} className="img_icon" alt="Email" />
              <input type="email" name="email" placeholder="Email" className="input_field" required onChange={(e) => setEmail(e.target.value)} />
            </div>
            <div className="input">
              <img src={password_icon} className="img_icon" alt="Password" />
              <input type="password" name="psw" placeholder="Password" className="input_field" required onChange={(e) => setPassword(e.target.value)} />
            </div>
          </div>
          <div className="submit_panel">
            <input className="submit" type="submit" value="Register" />
          </div>
        </form>
      </div>
    </div>
  );
};

export default Register;
