import { useState } from "react";
import { AppListing } from "./components/AppListing";
import { AppDetails } from "./components/AppDetails";
import { AppInfo } from "./types";

export default function App() {
  const [selectedInfo, setSelectedInfo] = useState<AppInfo | undefined>(undefined);

  return (
    <div className="app-shell">
      <AppListing
        onSelectApp={(appInfo) => {
          setSelectedInfo(appInfo);
        }}
      />
      <AppDetails appInfo={selectedInfo} />
    </div>
  );
}
