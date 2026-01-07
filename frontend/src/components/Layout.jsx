import React from 'react';
import { AppBar, Toolbar, Typography, Button, Box } from '@mui/material';
import { Link, useNavigate } from 'react-router-dom';
import useAuth from '../hooks/useAuth';

const Layout = ({ children }) => {
    const { user, logoutUser } = useAuth();
    const navigate = useNavigate();

    return (
        <Box sx={{ flexGrow: 1 }}>
            <AppBar position="static">
                <Toolbar>
                    <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
                        <Link to="/" style={{ textDecoration: 'none', color: 'inherit' }}>
                            MonitorSGC
                        </Link>
                    </Typography>
                    {user ? (
                        <>
                            <Button color="inherit" onClick={() => navigate('/dashboard')}>Dashboard</Button>
                            <Button color="inherit" onClick={logoutUser}>Logout</Button>
                            <Typography sx={{ ml: 2 }}>({user.role})</Typography>
                        </>
                    ) : (
                        <Button color="inherit" component={Link} to="/login">Login</Button>
                    )}
                </Toolbar>
            </AppBar>
            <Box component="main" sx={{ p: 3 }}>
                {children}
            </Box>
        </Box>
    );
};

export default Layout;
