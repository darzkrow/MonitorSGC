import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import HomePage from './pages/HomePage';
import LoginPage from './pages/LoginPage';
import ProtectedRoute from './components/ProtectedRoute';
import Layout from './components/Layout';
import Dashboard from './components/Dashboard';

function App() {
    return (
        <Router>
            <AuthProvider>
                <Layout>
                    <Routes>
                        <Route path="/login" element={<LoginPage />} />
                        <Route path="/" element={<HomePage />} />
                        
                        {/* Protected Routes */}
                        <Route element={<ProtectedRoute allowedRoles={['ADMINISTRATOR', 'TECHNICIAN', 'ANALYST']} />}>
                           <Route path="/dashboard" element={<Dashboard />} />
                        </Route>

                         {/* Admin only */}
                        <Route element={<ProtectedRoute allowedRoles={['ADMINISTRATOR']} />}>
                           {/* Add admin specific routes here, e.g., /users */}
                        </Route>

                    </Routes>
                </Layout>
            </AuthProvider>
        </Router>
    );
}

export default App;
