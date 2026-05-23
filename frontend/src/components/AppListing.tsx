import { useState, useEffect } from "react";
import { AppInfo } from "../types";
import { fetch_apps, upsert_app } from "../api";

export const AppListing = ({
  onSelectApp,
}: {
  onSelectApp: (appInfo?: AppInfo) => void;
}) => {
  const [apps, setApps] = useState<AppInfo[]>([]);
  const [selectedApp, setSelectedApp] = useState<AppInfo | null>(null);
  const [newAppId, setNewAppId] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    // Fetch the list of apps from the backend API
    setLoading(true);
    fetch_apps()
      .then((data) => {
        setApps(data);
        if (data.length > 0) {
          setSelectedApp(data[0]);
          onSelectApp(data[0]);
        }
      })
      .catch((error) => {
        console.error("Error fetching apps:", error);
      })
      .finally(() => {
        setLoading(false);
      });
  }, []);

  const handleAppSelect = (app: AppInfo) => {
    setSelectedApp(app);
    onSelectApp(app);
  };
  const handleAddApp = async (event: React.MouseEvent<HTMLButtonElement>) => {
    try {
      setLoading(true);
      const result = await upsert_app(newAppId);
      if (result) {
        const updatedApps = await fetch_apps();
        setApps(updatedApps);
        const newApp = updatedApps.find((app) => app.id === newAppId);
        if (newApp) {
          setSelectedApp(newApp);
          onSelectApp(newApp);
        }
        setNewAppId("");
      }
    } catch (error) {
      console.error("Error adding/upserting app:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <aside className="catalog-panel">
      <div className="panel-copy">
        <p className="eyebrow">IOS-RSS-Feed Directory</p>
        <h1>Apps</h1>
        <p className="panel-intro">Browse app's reviews</p>
      </div>
      {loading && (
        <div className="app-loader">
          <p>Loading...</p>
        </div>
      )}
      <div className="app-add-new">
        <input
          placeholder="Add new app..."
          value={newAppId}
          onChange={(e) => setNewAppId(e.target.value)}
        />
        <button
          type="button"
          onClick={handleAddApp}
          disabled={!newAppId.trim()}
        >
          Add
        </button>
      </div>

      <div className="app-list" role="list" aria-label="Apps">
        {apps.map((app) => {
          const isActive = app.id === selectedApp.id;

          return (
            <button
              key={app.id}
              type="button"
              className={`app-card${isActive ? " active" : ""}`}
              onClick={() => handleAppSelect(app)}
            >
              <p>{app.id}</p>
              <strong>{app.author}</strong>
            </button>
          );
        })}
      </div>
    </aside>
  );
};
