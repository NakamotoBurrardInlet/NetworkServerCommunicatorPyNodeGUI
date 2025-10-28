// server.js (Node.js/NPM)

const net = require('net');
const PORT = 65432; // Chosen port for communication

const server = net.createServer((socket) => {
    console.log('Python client connected.');

    // --- Main Looping Functional Data (Conceptual Network/Seed Data) ---
    const sendData = setInterval(() => {
        const timestamp = new Date().toISOString();
        // Replace this with actual network traffic/system/cache monitoring logic
        const mock_data = {
            id: Math.floor(Math.random() * 1000),
            timestamp: timestamp,
            traffic_in_kb: (Math.random() * 500).toFixed(2),
            traffic_out_kb: (Math.random() * 800).toFixed(2),
            seed_id: `S-${Math.floor(Math.random() * 20)}`,
            status: Math.random() > 0.5 ? 'COMPLETED' : 'TRANSFERRING',
            memory_usage_mb: process.memoryUsage().rss / 1024 / 1024,
        };
        
        // Send data as a JSON string
        socket.write(JSON.stringify(mock_data) + '\n'); 
        console.log(`Sent: ${mock_data.seed_id}`);
    }, 1000);

    socket.on('end', () => {
        clearInterval(sendData);
        console.log('Client disconnected.');
    });
    
    socket.on('error', (err) => {
        console.error('Socket error:', err);
    });
});

server.listen(PORT, () => {
    console.log(`Node Server listening on port ${PORT}`);
}); 

