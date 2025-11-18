import { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [reviews, setReviews] = useState([])
  const [loading, setLoading] = useState(true)
  const [isDemoMode, setIsDemoMode] = useState(false)

  // Mock data for preview purposes when backend is unreachable
  const mockReviews = [
    {
      id: 1,
      user_name: "Alice (Demo)",
      product_name: "iPhone 15",
      product_review: "Battery life is amazing! Lasts all day.",
      created_at: new Date().toISOString()
    },
    {
      id: 2,
      user_name: "Bob (Demo)",
      product_name: "Sony WH-1000XM5",
      product_review: "Noise cancellation is top notch.",
      created_at: new Date(Date.now() - 3600000).toISOString() // 1 hour ago
    },
    {
      id: 3,
      user_name: "Charlie (Demo)",
      product_name: "MacBook Air",
      product_review: "Super lightweight and fast.",
      created_at: new Date(Date.now() - 86400000).toISOString() // 1 day ago
    }
  ]

  const fetchReviews = async () => {
    try {
      // Try to fetch from the real backend
      const response = await axios.get('http://localhost:8000/api/reviews', { timeout: 2000 })
      setReviews(response.data)
      setLoading(false)
      setIsDemoMode(false)
    } catch (error) {
      console.warn("Backend unreachable, switching to demo data:", error.message)
      // Fallback to mock data if backend fails (Network Error)
      setReviews(mockReviews)
      setLoading(false)
      setIsDemoMode(true)
    }
  }

  // Initial fetch + Polling every 5 seconds
  useEffect(() => {
    fetchReviews()
    const interval = setInterval(fetchReviews, 5000)
    return () => clearInterval(interval)
  }, [])


  return (
    <>
      <div className="app-container">
        <header>
          <h1>WhatsApp Review Collector</h1>
          <p>Live Feed</p>
        </header>

        {isDemoMode && (
          <div className="demo-banner">
            ⚠️ <strong>Demo Mode:</strong> Backend not detected. Showing mock data. <br/>
            (Start your FastAPI server on port 8000 to see live data)
          </div>
        )}

        {loading ? (
          <p className="loading">Loading...</p>
        ) : (
          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>User</th>
                  <th>Product</th>
                  <th>Review</th>
                  <th>Time</th>
                </tr>
              </thead>
              <tbody>
                {reviews.length === 0 ? (
                  <tr>
                    <td colSpan="4" style={{textAlign: "center"}}>No reviews yet.</td>
                  </tr>
                ) : (
                  reviews.map((review) => (
                    <tr key={review.id}>
                      <td className="fw-bold">{review.user_name}</td>
                      <td><span className="badge">{review.product_name}</span></td>
                      <td>{review.product_review}</td>
                      <td className="text-muted">
                        {new Date(review.created_at).toLocaleTimeString()}
                      </td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </>
  )
}

export default App