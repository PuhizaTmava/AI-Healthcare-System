import { useEffect, useState } from "react";
import { useAuth } from "./context/AuthContext";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const { user, token, login, logout } = useAuth();

  const [doctors, setDoctors] = useState<any[]>([]);
  const [aiText, setAiText] = useState("");
  const [aiResponse, setAiResponse] = useState("");
  const [appointments, setAppointments] = useState<any[]>([]);

  const [loginForm, setLoginForm] = useState({
    email: "",
    password: "",
  });

  const [registerForm, setRegisterForm] = useState({
    full_name: "",
    email: "",
    password: "",
  });

  const [appointment, setAppointment] = useState({
    doctor_id: "",
    appointment_date: "",
    reason: "",
  });

  useEffect(() => {
    fetch(`${API_URL}/doctors/`)
      .then((res) => res.json())
      .then((data) => setDoctors(data));
  }, []);

  const loadAppointments = async () => {
    if (!user) return;

    const res = await fetch(
      `${API_URL}/appointments/patient/${user.id}`
    );

    const data = await res.json();

    setAppointments(data);
  };

  const handleLogin = async () => {
    const res = await fetch(`${API_URL}/auth/login`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(loginForm),
    });

    const data = await res.json();

    if (data.access_token) {
      login(data.user, data.access_token);

      alert("Login successful");

      setLoginForm({
        email: "",
        password: "",
      });

    } else {
      alert("Login failed");
    }
  };

  const handleRegister = async () => {
    const res = await fetch(`${API_URL}/auth/register`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(registerForm),
    });

    const data = await res.json();

    if (res.ok) {
      alert("Registration successful");

      console.log(data);

      setRegisterForm({
        full_name: "",
        email: "",
        password: "",
      });

    } else {
      alert("Registration failed");
    }
  };

  const handleBookAppointment = async () => {
    if (!user) {
      alert("Please login first");
      return;
    }

    const res = await fetch(`${API_URL}/appointments/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        patient_id: user.id,
        doctor_id: Number(appointment.doctor_id),
        appointment_date: appointment.appointment_date,
        reason: appointment.reason,
      }),
    });

    if (res.ok) {
      alert("Appointment booked successfully");

      loadAppointments();

      setAppointment({
        doctor_id: "",
        appointment_date: "",
        reason: "",
      });

    } else {
      alert("Failed to book appointment");
    }
  };

  const handleAI = async () => {
    const res = await fetch(`${API_URL}/ai/symptoms`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        symptoms: aiText,
      }),
    });

    const data = await res.json();

    setAiResponse(data.recommended_specialist);

    setAiText("");
  };

  const inputStyle = {
    padding: "10px",
    margin: "6px",
    borderRadius: "6px",
    border: "1px solid #ccc",
    width: "250px",
  };

  const buttonStyle = {
    padding: "10px 16px",
    margin: "6px",
    borderRadius: "6px",
    border: "none",
    background: "#2563eb",
    color: "white",
    cursor: "pointer",
  };

  return (
    <div
      style={{
        maxWidth: "900px",
        margin: "40px auto",
        padding: "30px",
        fontFamily: "Arial",
        backgroundColor: "#f9fafb",
        borderRadius: "12px",
        boxShadow: "0 2px 10px rgba(0,0,0,0.1)",
      }}
    >
      <h1 style={{ color: "#2563eb" }}>
        AI Healthcare System
      </h1>

      <hr />

      <h2>Login</h2>

      {!user ? (
        <div>
          <input
            style={inputStyle}
            placeholder="Email"
            value={loginForm.email}
            onChange={(e) =>
              setLoginForm({
                ...loginForm,
                email: e.target.value,
              })
            }
          />

          <input
            style={inputStyle}
            placeholder="Password"
            type="password"
            value={loginForm.password}
            onChange={(e) =>
              setLoginForm({
                ...loginForm,
                password: e.target.value,
              })
            }
          />

          <button
            style={buttonStyle}
            onClick={handleLogin}
          >
            Login
          </button>
        </div>
      ) : (
        <div>
          <p>
            Logged in as:{" "}
            <b>{user.full_name}</b> ({user.role})
          </p>

          <p>
            JWT token exists:{" "}
            {token ? "Yes" : "No"}
          </p>

          <button
            style={buttonStyle}
            onClick={logout}
          >
            Logout
          </button>
        </div>
      )}

      <hr />

      <h2>Register</h2>

      <div>
        <input
          style={inputStyle}
          placeholder="Full Name"
          value={registerForm.full_name}
          onChange={(e) =>
            setRegisterForm({
              ...registerForm,
              full_name: e.target.value,
            })
          }
        />

        <input
          style={inputStyle}
          placeholder="Email"
          value={registerForm.email}
          onChange={(e) =>
            setRegisterForm({
              ...registerForm,
              email: e.target.value,
            })
          }
        />

        <input
          style={inputStyle}
          type="password"
          placeholder="Password"
          value={registerForm.password}
          onChange={(e) =>
            setRegisterForm({
              ...registerForm,
              password: e.target.value,
            })
          }
        />

        <button
          style={buttonStyle}
          onClick={handleRegister}
        >
          Register
        </button>
      </div>

      <hr />

      <h2>Doctors</h2>

      <div
  style={{
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
    gap: "15px",
  }}
>
  {doctors.map((doctor) => (
    <div
      key={doctor.id}
      style={{
        background: "white",
        padding: "16px",
        borderRadius: "10px",
        boxShadow: "0 2px 8px rgba(0,0,0,0.08)",
        border: "1px solid #e5e7eb",
      }}
    >
      <h3
        style={{
          margin: "0 0 8px 0",
          color: "#2563eb",
          fontSize: "18px",
        }}
      >
        {doctor.full_name}
      </h3>

      <p style={{ margin: "4px 0" }}>
        🩺 {doctor.specialization}
      </p>

      <p style={{ margin: "4px 0" }}>
        ⭐ {doctor.rating}
      </p>
    </div>
  ))}
</div>

      <hr />

      <h2>Book Appointment</h2>

      {user ? (
        <div>
          <select
  style={inputStyle}
  value={appointment.doctor_id}
  onChange={(e) =>
    setAppointment({
      ...appointment,
      doctor_id: e.target.value,
    })
  }
>
  <option value="">Select doctor</option>

  {doctors.map((doctor) => (
    <option key={doctor.id} value={doctor.id}>
      {doctor.full_name} - {doctor.specialization}
    </option>
  ))}
</select>

          <input
            style={inputStyle}
            type="datetime-local"
            value={appointment.appointment_date}
            onChange={(e) =>
              setAppointment({
                ...appointment,
                appointment_date: e.target.value,
              })
            }
          />

          <input
            style={inputStyle}
            placeholder="Reason"
            value={appointment.reason}
            onChange={(e) =>
              setAppointment({
                ...appointment,
                reason: e.target.value,
              })
            }
          />

          <button
            style={buttonStyle}
            onClick={handleBookAppointment}
          >
            Book Appointment
          </button>
        </div>
      ) : (
        <p>Please login first.</p>
      )}

      <hr />

      <h2>My Appointments</h2>

      {user ? (
        <div>
          <button
            style={buttonStyle}
            onClick={loadAppointments}
          >
            Load My Appointments
          </button>

          {appointments.map((appointment) => (
            <div
              key={appointment.id}
              style={{
                background: "white",
                padding: "12px",
                borderRadius: "8px",
                marginTop: "10px",
              }}
            >
            <p>
             <b>Doctor:</b>{" "}
             {
             doctors.find(
              (doctor) => doctor.id === appointment.doctor_id
             )?.full_name
            }
            </p>

              <p>
                <b>Date:</b>{" "}
                {appointment.appointment_date}
              </p>

              <p>
                <b>Reason:</b>{" "}
                {appointment.reason}
              </p>

              <p>
                <b>Status:</b>{" "}
                {appointment.status}
              </p>
            </div>
          ))}
        </div>
      ) : (
        <p>Please login to see appointments.</p>
      )}

      <hr />

      <h2>AI Symptom Checker</h2>

      <input
        style={inputStyle}
        placeholder="Example: I have headache"
        value={aiText}
        onChange={(e) => setAiText(e.target.value)}
      />

      <button
        style={buttonStyle}
        onClick={handleAI}
      >
        Analyze
      </button>

      {aiResponse && (
        <p>
          Recommended specialist:{" "}
          <b>{aiResponse}</b>
        </p>
      )}
    </div>
  );
}

export default App;