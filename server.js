const http = require('http');

const PORT = process.env.PORT || 18789;

const server = http.createServer((req, res) => {
  if (req.url === '/health' || req.url === '/') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({
      status: 'online',
      message: 'AI Agents Hub Cloud Gateway Active',
      timestamp: new Date().toISOString(),
      agents: {
        hermes: 'configured',
        openclaw: 'configured',
        claude: 'configured',
        strix: 'configured'
      }
    }));
    return;
  }

  res.writeHead(404, { 'Content-Type': 'text/plain' });
  res.end('Not Found');
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`🚀 AI Agents Gateway Server actively listening on 0.0.0.0:${PORT}`);
});
