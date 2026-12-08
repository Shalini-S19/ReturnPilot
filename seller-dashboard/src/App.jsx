import { useEffect } from "react";
import { getReturns } from "./api/returnsApi";

function App() {
  useEffect(() => {
    getReturns().then((data) => console.log(data));
  }, []);

  return <h1>ReturnPilot Seller Dashboard</h1>;
}

export default App;