import { useState, useEffect } from "react";
import { AppInfo, Review } from "../types";
import { fetch_reviews } from "../api";

export const AppDetails = ({ appInfo }: { appInfo: AppInfo }) => {
  const [selectedApp, setSelectedApp] = useState<AppInfo>(appInfo);
  const [reviews, setReviews] = useState<Review[]>([]);
  const [period, setPeriod] = useState<string>("48h");
  useEffect(() => {
    if (!appInfo) {
      return;
    }
    setSelectedApp(appInfo);
    fetch_reviews(appInfo.id, period).then(setReviews);
  }, [appInfo, period]);

  if (!selectedApp) {
    return (
      <main className="detail-panel">
        <p className="placeholder">Select an app to see details</p>
      </main>
    );
  }

  return (
    <main className="detail-panel">
      <div className="hero-card">
        <div>
          <p className="eyebrow">Selected App</p>
          <h2>{selectedApp.title}</h2>
          <div>
            <span className="eyebrow">Period</span>
            <select value={period} onChange={(e) => setPeriod(e.target.value)}>
              <option value="48h">Last 48 hours</option>
              <option value="7d">Last 7 days</option>
              <option value="30d">Last 30 days</option>
              <option value="all">All Time</option>
            </select>
          </div>
        </div>

        <div className="hero-metrics">
          <div>
            <span>Author</span>
            <strong>{selectedApp.author}</strong>
          </div>
          <div>
            <span>Reviews</span>
            <strong>{reviews.length}</strong>
          </div>
        </div>
      </div>

      <section>
        <article className="detail-card reviews-card">
          <p className="eyebrow">Reviews</p>
          <div className="review-list">
            {reviews.map((review) => (
              <article
                key={`${review.author}-${review.time}`}
                className="review-item"
              >
                <div className="review-head">
                  <strong>{review.author}</strong>
                  <span>{review.rating}/5</span>
                </div>
                <p>{review.content}</p>
                <time dateTime={review.updated}>
                  {formatDatetime(review.updated)}
                </time>
              </article>
            ))}
            {reviews.length === 0 && (
              <p>No reviews found for the selected period.</p>
            )}
          </div>
        </article>
      </section>
    </main>
  );
};

const formatDatetime = (dateStr: string) => {
  // 2026-05-16T09:38:36-07:00 -> May 16, 2026 with time
  const date = new Date(dateStr);
  return date.toLocaleDateString(undefined, {
    year: "numeric",
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
};
