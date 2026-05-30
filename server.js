const axios = require('axios');
app.post('/api/crop_health', async (req, res) => {
  const base64 = req.body.image;
  try {
    const resp = await axios.post('https://api.kindwise.com/crop.health/v1/detect', {
      image: base64,
      language: 'en'
    }, {
      headers: { 'Api-Key': 'YOUR_CROP_HEALTH_API_KEY' }
    });
    res.json(resp.data);
  } catch (err) {
    console.error(err.response?.data || err);
    res.status(500).json({ error: 'crop.health call failed' });
  }
});