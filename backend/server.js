const express = require('express');
const cors = require('cors');
const axios = require('axios');
const nodemailer = require('nodemailer');
require('dotenv').config();

const app = express();
app.use(cors());
app.use(express.json());

const transporter = nodemailer.createTransport({
    service: 'gmail',
    auth: {
        user: process.env.EMAIL_USER,
        pass: process.env.EMAIL_PASS
    }
});

app.post('/api/research', async (req, res) => {
    const { topic, emailId } = req.body;

    if (!topic || !emailId) {
        return res.status(400).json({ success: false, error: "Topic and Email ID are required!" });
    }

    try {
        console.log(`\n[START] Request received for Topic: "${topic}"`);
        console.log(` Calling Python (FastAPI)...`);

        const pythonResponse = await axios.post('http://localhost:8000/api/research-and-draft', {
            topic: topic
        });

        const draftedEmailText = pythonResponse.data.data;
        
        console.log(`✅Email drafted And Send to Nodemailer`);

        const mailOptions = {
            from: process.env.EMAIL_USER,
            to: emailId.join(','),
            subject: `AI Research Report: ${topic}`,
            html: draftedEmailText
        };

        await transporter.sendMail(mailOptions);
        
        console.log(`📬 [SUCCESS] Email delivered to ${emailId}!`);

        res.status(200).json({ 
            success: true, 
            message: "Research completed and email sent successfully!" 
        });

    } catch (error) {
        console.error("❌ [ERROR] Something went wrong:", error.message);
        res.status(500).json({ 
            success: false, 
            error: "Failed to process research and send email." 
        });
    }
});

const PORT = 5000;
app.listen(PORT, () => {
    console.log(`\n=========================================`);
    console.log(`🏢 Node.js Manager is listening on PORT ${PORT}`);
    console.log(`=========================================\n`);
});