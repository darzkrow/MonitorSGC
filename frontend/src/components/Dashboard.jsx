import React, { useState, useEffect } from 'react';
import useAuth from '../hooks/useAuth';
import api from '../services/api';
import { 
    Typography, 
    Box, 
    Card, 
    CardContent, 
    Grid, 
    Chip,
    Button,
    Table,
    TableBody,
    TableCell,
    TableContainer,
    TableHead,
    TableRow,
    Paper
} from '@mui/material';

const Dashboard = () => {
    const { user } = useAuth();
    const [targets, setTargets] = useState([]);
    const [incidents, setIncidents] = useState([]);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const targetsRes = await api.get('/targets/');
                setTargets(targetsRes.data);
                const incidentsRes = await api.get('/incidents/');
                setIncidents(incidentsRes.data);
            } catch (error) {
                console.error("Failed to fetch data", error);
            }
        };
        fetchData();
    }, []);

    // Simple check to see if a service is online (no recent incidents)
    const isOnline = (targetId) => {
        const recentIncidents = incidents.filter(inc => inc.target.id === targetId && inc.status === 'REPORTED');
        return recentIncidents.length === 0;
    }
    
    // Role-based rendering logic
    const canManageTargets = user.role === 'ADMINISTRATOR';
    const canResolveIncidents = ['ADMINISTRATOR', 'TECHNICIAN'].includes(user.role);

    return (
        <Box sx={{ flexGrow: 1 }}>
            <Typography variant="h4" gutterBottom>Dashboard</Typography>
            
            <Grid container spacing={3}>
                {targets.map(target => (
                    <Grid item xs={12} sm={6} md={4} key={target.id}>
                        <Card>
                            <CardContent>
                                <Typography variant="h5">{target.name}</Typography>
                                <Typography color="textSecondary">{target.url}</Typography>
                                <Chip 
                                    label={isOnline(target.id) ? 'Online' : 'Offline'} 
                                    color={isOnline(target.id) ? 'success' : 'error'}
                                    sx={{ mt: 1 }}
                                />
                                {canManageTargets && (
                                    <Button size="small" sx={{ ml: 2 }}>Manage</Button>
                                )}
                            </CardContent>
                        </Card>
                    </Grid>
                ))}
            </Grid>

            <Typography variant="h5" sx={{ mt: 4, mb: 2 }}>Incident Log</Typography>
            <TableContainer component={Paper}>
                <Table>
                    <TableHead>
                        <TableRow>
                            <TableCell>Service</TableCell>
                            <TableCell>Error</TableCell>
                            <TableCell>Timestamp</TableCell>
                            <TableCell>Status</TableCell>
                            {canResolveIncidents && <TableCell>Actions</TableCell>}
                        </TableRow>
                    </TableHead>
                    <TableBody>
                        {incidents.map(incident => (
                            <TableRow key={incident.id}>
                                <TableCell>{incident.target.name}</TableCell>
                                <TableCell>{incident.error_message}</TableCell>
                                <TableCell>{new Date(incident.timestamp).toLocaleString()}</TableCell>
                                <TableCell>
                                    <Chip label={incident.status} color={incident.status === 'RESOLVED' ? 'primary' : 'warning'} />
                                </TableCell>
                                {canResolveIncidents && (
                                    <TableCell>
                                        {incident.status === 'REPORTED' && <Button size="small">Resolve</Button>}
                                    </TableCell>
                                )}
                            </TableRow>
                        ))}
                    </TableBody>
                </Table>
            </TableContainer>
        </Box>
    );
};

export default Dashboard;
