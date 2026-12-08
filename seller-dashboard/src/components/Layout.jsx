import { NavLink, Outlet } from "react-router-dom";

function Layout() {
  return (
    <div className="app">
      <aside className="sidebar">
        <h2 className="logo">ReturnPilot</h2>
        <nav>
          <NavLink to="/" end>Dashboard</NavLink>
          <NavLink to="/returns">Returns</NavLink>
          <NavLink to="/analytics">Analytics</NavLink>
        </nav>
      </aside>

      <div className="main">
        <header className="topbar">
          <span>Seller Dashboard</span>
          <span className="seller">Welcome, Seller</span>
        </header>
        <main className="content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}

export default Layout;