import axios from 'axios'

const API_BASE = 'http://localhost:4000/api'

export async function fetchArticles() {
  const response = await axios.get(`${API_BASE}/articles`)
  return response.data
}