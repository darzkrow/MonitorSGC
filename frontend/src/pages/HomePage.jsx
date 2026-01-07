import React from 'react';
import { Typography, Container, Box } from '@mui/material';

const HomePage = () => {
    return (
        <Container>
            <Box sx={{ my: 4 }}>
                <Typography variant="h4" component="h1" gutterBottom>
                    Bienvenido al Sistema de Monitoreo de Servicios (MonitorSGC)
                </Typography>
                <Typography variant="body1">
                    Este es el portal principal. Por favor, inicie sesión para acceder al dashboard y ver el estado de los servicios.
                </Typography>
            </Box>
        </Container>
    );
};

export default HomePage;
