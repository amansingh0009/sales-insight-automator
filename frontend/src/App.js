import React, { useState } from "react";

function App() {

  const [file, setFile] = useState(null);
  const [email, setEmail] = useState("");
  const [result, setResult] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    const formData = new FormData();
    formData.append("file", file);
    formData.append("email", email);

    const res = await fetch("http://127.0.0.1:8000/analyze", {
      method: "POST",
      body: formData
    });

    const data = await res.json();
    setResult(data.summary);
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>Sales Insight Automator</h1>

      <form onSubmit={handleSubmit}>
        <input
          type="file"
          onChange={(e) => setFile(e.target.files[0])}
          required
        />

        <br /><br />

        <input
          type="email"
          placeholder="Enter email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />

        <br /><br />

        <button type="submit">Analyze</button>
      </form>

      <br />

      <h3>Result</h3>
      <p>{result}</p>
    </div>
  );
}

export default App;