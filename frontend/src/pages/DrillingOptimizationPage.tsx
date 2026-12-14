import React, { useState } from 'react';
import {
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  Button,
  Box,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Paper,
  Alert,
  CircularProgress,
  Chip,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Slider,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
} from '@mui/material';
import {
  Build,
  PlayArrow,
  Assessment,
  LocationOn,
  AttachMoney,
  TrendingUp,
  Warning,
} from '@mui/icons-material';
import { ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const DrillingOptimizationPage: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [optimizationResults, setOptimizationResults] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [budget, setBudget] = useState(1000000);
  const [maxDepth, setMaxDepth] = useState(1000);
  const [constraints, setConstraints] = useState({
    environmental: 'medium',
    technical: 'high',
    economic: 'high',
  });

  const handleOptimization = async () => {
    setLoading(true);
    setError(null);
    
    try {
      // Simulation d'optimisation
      await new Promise(resolve => setTimeout(resolve, 3000));
      
      const mockResults = {
        locations: [
          {
            id: 1,
            x: 100,
            y: 200,
            depth: 150,
            potential: 0.95,
            cost: 250000,
            roi: 0.35,
            risk: 'Faible',
            minerals: ['Cuivre', 'Or'],
            priority: 'Haute',
          },
          {
            id: 2,
            x: 300,
            y: 150,
            depth: 200,
            potential: 0.87,
            cost: 300000,
            roi: 0.28,
            risk: 'Moyen',
            minerals: ['Argent', 'Zinc'],
            priority: 'Haute',
          },
          {
            id: 3,
            x: 500,
            y: 300,
            depth: 120,
            potential: 0.72,
            cost: 200000,
            roi: 0.22,
            risk: 'Faible',
            minerals: ['Cuivre'],
            priority: 'Moyenne',
          },
          {
            id: 4,
            x: 200,
            y: 400,
            depth: 250,
            potential: 0.65,
            cost: 350000,
            roi: 0.18,
            risk: 'Élevé',
            minerals: ['Or'],
            priority: 'Basse',
          },
          {
            id: 5,
            x: 400,
            y: 100,
            depth: 180,
            potential: 0.58,
            cost: 280000,
            roi: 0.15,
            risk: 'Moyen',
            minerals: ['Plomb'],
            priority: 'Basse',
          },
        ],
        summary: {
          totalLocations: 5,
          highPotential: 2,
          mediumPotential: 2,
          lowPotential: 1,
          estimatedTotalCost: 1380000,
          estimatedROI: 0.24,
          recommendedLocations: [1, 2, 3],
        },
        recommendations: [
          'Prioriser les sites 1, 2 et 3 pour un ROI optimal',
          'Éviter le site 4 en raison du risque élevé',
          'Considérer un forage d\'exploration sur le site 5',
          'Budget recommandé: 750,000€ pour les 3 premiers sites',
        ],
      };
      
      setOptimizationResults(mockResults);
    } catch (err: unknown) {
      setError('Erreur lors de l\'optimisation');
    } finally {
      setLoading(false);
    }
  };

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'Haute': return 'success';
      case 'Moyenne': return 'warning';
      case 'Basse': return 'default';
      default: return 'default';
    }
  };

  const getRiskColor = (risk: string) => {
    switch (risk) {
      case 'Faible': return 'success';
      case 'Moyen': return 'warning';
      case 'Élevé': return 'error';
      default: return 'default';
    }
  };

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h3" component="h1" gutterBottom sx={{ textAlign: 'center', mb: 4 }}>
        Optimisation des Emplacements de Forage
      </Typography>
      
      {error && (
        <Alert severity="error" sx={{ mb: 3 }}>
          {error}
        </Alert>
      )}

      <Grid container spacing={3}>
        {/* Paramètres d'optimisation */}
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Paramètres d'Optimisation
              </Typography>
              
              <Box sx={{ mb: 3 }}>
                <Typography gutterBottom>
                  Budget disponible: {budget.toLocaleString()}€
                </Typography>
                <Slider
                  value={budget}
                  onChange={(e, value) => setBudget(value as number)}
                  min={100000}
                  max={5000000}
                  step={100000}
                  marks={[
                    { value: 100000, label: '100k€' },
                    { value: 1000000, label: '1M€' },
                    { value: 2500000, label: '2.5M€' },
                    { value: 5000000, label: '5M€' },
                  ]}
                />
              </Box>

              <Box sx={{ mb: 3 }}>
                <Typography gutterBottom>
                  Profondeur maximale: {maxDepth}m
                </Typography>
                <Slider
                  value={maxDepth}
                  onChange={(e, value) => setMaxDepth(value as number)}
                  min={100}
                  max={2000}
                  step={50}
                  marks={[
                    { value: 100, label: '100m' },
                    { value: 500, label: '500m' },
                    { value: 1000, label: '1000m' },
                    { value: 2000, label: '2000m' },
                  ]}
                />
              </Box>

              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Contrainte environnementale</InputLabel>
                <Select
                  value={constraints.environmental}
                  onChange={(e) => setConstraints({...constraints, environmental: e.target.value})}
                >
                  <MenuItem value="low">Faible</MenuItem>
                  <MenuItem value="medium">Moyenne</MenuItem>
                  <MenuItem value="high">Élevée</MenuItem>
                </Select>
              </FormControl>

              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Contrainte technique</InputLabel>
                <Select
                  value={constraints.technical}
                  onChange={(e) => setConstraints({...constraints, technical: e.target.value})}
                >
                  <MenuItem value="low">Faible</MenuItem>
                  <MenuItem value="medium">Moyenne</MenuItem>
                  <MenuItem value="high">Élevée</MenuItem>
                </Select>
              </FormControl>

              <FormControl fullWidth sx={{ mb: 3 }}>
                <InputLabel>Contrainte économique</InputLabel>
                <Select
                  value={constraints.economic}
                  onChange={(e) => setConstraints({...constraints, economic: e.target.value})}
                >
                  <MenuItem value="low">Faible</MenuItem>
                  <MenuItem value="medium">Moyenne</MenuItem>
                  <MenuItem value="high">Élevée</MenuItem>
                </Select>
              </FormControl>

              <Button
                variant="contained"
                startIcon={<Build />}
                onClick={handleOptimization}
                disabled={loading}
                fullWidth
                size="large"
              >
                {loading ? 'Optimisation...' : 'Optimiser les Forages'}
              </Button>
            </CardContent>
          </Card>

          {/* Résumé des résultats */}
          {optimizationResults && (
            <Card sx={{ mt: 3 }}>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Résumé de l'Optimisation
                </Typography>
                
                <Box sx={{ mb: 2 }}>
                  <Typography variant="body2" color="text.secondary">
                    Sites recommandés
                  </Typography>
                  <Typography variant="h4" color="primary">
                    {optimizationResults.summary.recommendedLocations.length}
                  </Typography>
                </Box>

                <Box sx={{ mb: 2 }}>
                  <Typography variant="body2" color="text.secondary">
                    Coût total estimé
                  </Typography>
                  <Typography variant="h6">
                    {optimizationResults.summary.estimatedTotalCost.toLocaleString()}€
                  </Typography>
                </Box>

                <Box sx={{ mb: 2 }}>
                  <Typography variant="body2" color="text.secondary">
                    ROI estimé
                  </Typography>
                  <Typography variant="h6" color="success.main">
                    {(optimizationResults.summary.estimatedROI * 100).toFixed(1)}%
                  </Typography>
                </Box>

                <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                  <Chip
                    label={`${optimizationResults.summary.highPotential} haute priorité`}
                    color="success"
                    size="small"
                  />
                  <Chip
                    label={`${optimizationResults.summary.mediumPotential} moyenne priorité`}
                    color="warning"
                    size="small"
                  />
                  <Chip
                    label={`${optimizationResults.summary.lowPotential} basse priorité`}
                    color="default"
                    size="small"
                  />
                </Box>
              </CardContent>
            </Card>
          )}
        </Grid>

        {/* Visualisation et résultats */}
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Carte des Emplacements Optimaux
              </Typography>
              
              <Box sx={{ height: 400, backgroundColor: '#f5f5f5', borderRadius: 1, mb: 2 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <ScatterChart>
                    <CartesianGrid />
                    <XAxis type="number" dataKey="x" name="X" />
                    <YAxis type="number" dataKey="y" name="Y" />
                    <Tooltip cursor={{ strokeDasharray: '3 3' }} />
                    {optimizationResults && (
                      <Scatter
                        data={optimizationResults.locations}
                        fill="#8884d8"
                      />
                    )}
                  </ScatterChart>
                </ResponsiveContainer>
              </Box>

              <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                <Chip icon={<LocationOn />} label="Emplacements" color="primary" />
                <Chip icon={<AttachMoney />} label="Coût" color="secondary" />
                <Chip icon={<TrendingUp />} label="ROI" color="success" />
                <Chip icon={<Warning />} label="Risque" color="warning" />
              </Box>
            </CardContent>
          </Card>

          {/* Tableau des résultats */}
          {optimizationResults && (
            <Card sx={{ mt: 3 }}>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Détails des Emplacements
                </Typography>
                
                <TableContainer>
                  <Table>
                    <TableHead>
                      <TableRow>
                        <TableCell>ID</TableCell>
                        <TableCell>Position</TableCell>
                        <TableCell>Profondeur</TableCell>
                        <TableCell>Potentiel</TableCell>
                        <TableCell>Coût</TableCell>
                        <TableCell>ROI</TableCell>
                        <TableCell>Risque</TableCell>
                        <TableCell>Minerais</TableCell>
                        <TableCell>Priorité</TableCell>
                      </TableRow>
                    </TableHead>
                    <TableBody>
                      {optimizationResults.locations.map((location: any) => (
                        <TableRow key={location.id}>
                          <TableCell>{location.id}</TableCell>
                          <TableCell>
                            ({location.x}, {location.y})
                          </TableCell>
                          <TableCell>{location.depth}m</TableCell>
                          <TableCell>
                            <Chip
                              label={`${(location.potential * 100).toFixed(0)}%`}
                              color={location.potential > 0.8 ? 'success' : location.potential > 0.6 ? 'warning' : 'default'}
                              size="small"
                            />
                          </TableCell>
                          <TableCell>{location.cost.toLocaleString()}€</TableCell>
                          <TableCell>
                            <Chip
                              label={`${(location.roi * 100).toFixed(0)}%`}
                              color={location.roi > 0.25 ? 'success' : location.roi > 0.15 ? 'warning' : 'default'}
                              size="small"
                            />
                          </TableCell>
                          <TableCell>
                            <Chip
                              label={location.risk}
                              color={getRiskColor(location.risk)}
                              size="small"
                            />
                          </TableCell>
                          <TableCell>
                            <Box sx={{ display: 'flex', gap: 0.5, flexWrap: 'wrap' }}>
                              {location.minerals.map((mineral: string, index: number) => (
                                <Chip
                                  key={index}
                                  label={mineral}
                                  size="small"
                                  variant="outlined"
                                />
                              ))}
                            </Box>
                          </TableCell>
                          <TableCell>
                            <Chip
                              label={location.priority}
                              color={getPriorityColor(location.priority)}
                              size="small"
                            />
                          </TableCell>
                        </TableRow>
                      ))}
                    </TableBody>
                  </Table>
                </TableContainer>
              </CardContent>
            </Card>
          )}
        </Grid>
      </Grid>

      {/* Recommandations */}
      {optimizationResults && (
        <Card sx={{ mt: 3 }}>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              Recommandations
            </Typography>
            <List>
              {optimizationResults.recommendations.map((recommendation: string, index: number) => (
                <ListItem key={index}>
                  <ListItemIcon>
                    <Assessment color="primary" />
                  </ListItemIcon>
                  <ListItemText primary={recommendation} />
                </ListItem>
              ))}
            </List>
          </CardContent>
        </Card>
      )}
    </Container>
  );
};

export default DrillingOptimizationPage;
