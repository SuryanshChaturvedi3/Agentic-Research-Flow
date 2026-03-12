import { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [topic, setTopic] = useState('');
  const [emailId, setEmailId] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [message, setMessage] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setMessage('');

    try {
      console.log("Node.js Manager ko request bhej rahe hain...");
       
           const emailArray = emailId.split(',').map(email => email.trim());

       
      const response = await axios.post('http://localhost:5000/api/research', {
        topic: topic,
         emailId: emailArray
      });

      if (response.data.success) {
        setMessage(`✅ Success! Email sent to ${emailArray.length} recipients.`);
        setTopic('');
        setEmailId('');
      }

    } catch (error) {
      console.error(error);
      setMessage("❌ Error: Could not send the email. Backend check karo.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <div className="glass-card">
        <div className="header">
          <h1>🤖 AI Research Agent</h1>
          <p>Enter a topic, and I will research the last 6 months of data and email a professional report!</p>
        </div>

        <form onSubmit={handleSubmit} className="form-container">
          <div className="input-group">
            <input 
              type="text" 
              placeholder="Enter Research Topic (e.g., Quantum Computing)" 
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              required
              className="modern-input"
            />
          </div>
          
          <div className="input-group">
            <input 
              type="email" 
              placeholder="Enter Target Email ID  &Enter emails separated by commas (e.g. a@b.com, c@d.com)" 
              value={emailId}
              onChange={(e) => setEmailId(e.target.value)}
              required
              className="modern-input"
            />
          </div>

          <button 
            type="submit" 
            disabled={isLoading}
            className={`modern-button ${isLoading ? 'loading' : ''}`}
          >  
            {isLoading ? (
              <span className="button-text">🧠 Researching & Drafting (Takes ~15s)...</span>
            ) : (
              <span className="button-text">🚀 Generate & Send Email</span>
            )}
          </button>
        </form>

        {message && (
          <div className={`message-box ${message.includes('✅') ? 'success' : 'error'}`}>
            {message}
          </div>
        )}
      </div>
    </div>
  );
}

export default App;