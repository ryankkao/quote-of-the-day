import React, { useState } from "react";
import "./App.css";

function App() {
  const [quote, setQuote] = useState("");

  async function getQuote() {
    try {
      // local backend for now
      const response = await fetch("http://127.0.0.1:5000/api/quote");
      const data = await response.json();
      setQuote(data.quote);
    } catch (error) {
      console.error("Error fetching quote:", error);
      setQuote("Could not load a quote.");
    }
  }

  return (
    <div className="App">
      <h1>Quote of the Day</h1>
      <button onClick={getQuote}>Get Quote</button>
      {quote && <p className="quote">{quote}</p>}
    </div>
  );
}

export default App;
