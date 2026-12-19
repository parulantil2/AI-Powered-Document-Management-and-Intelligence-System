
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";

import { AuthProvider } from "./context/AuthContext";

import Login from "./pages/Login";
import Register from "./pages/Register";

// Temporary dashboard placeholder
function Dashboard() {
  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>Welcome to DocuMind AI</h1>
      <p>Your login was successful!</p>
    </div>
  );
}

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <Routes>

          <Route path="/" element={<Navigate to="/login" replace />} />

          <Route path="/login" element={<Login />} />

          <Route path="/register" element={<Register />} />

          <Route path="/dashboard" element={<Dashboard />} />

        </Routes>
      </AuthProvider>
    </BrowserRouter>
  );
}

export default App;
