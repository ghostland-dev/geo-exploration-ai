import React, { useState } from 'react';
import {
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  Button,
  Box,
  Slider,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Paper,
  Alert,
  CircularProgress,
  Chip,
} from '@mui/material';
import {
  ThreeDRotation,
  PlayArrow,
  Visibility,
  VisibilityOff,
} from '@mui/icons-material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';

const Modeling3DPage: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [modelCreated, setModelCreated] = useState(false);
  const [resolution, setResolution] = useState(10);
  const [showDeposits, setShowDeposits] = useState(true);
  const [showFaults, setShowFaults] = useState(true);
  const [predictionResults, setPredictionResults] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const handleCreateModel = async () => {
    setLoading(true);
    setError(null);
    
    try {
      // Simulation de création de modèle
      await new Promise(resolve => setTimeout(resolve, 3000));
      setModelCreated(true);
      
      // Simulation de prédiction
      setPredictionResults({
        mineralDeposits: [
          { name: 'Cuivre', probability: 0.87, location: [-2, 0.5, -2] },
          { name: 'Argent', probability: 0.72, location: [2, 0.3, 2] },
          { name: 'Or', probability: 0.65, location: [0, 0.2, -3] },
        ],
        oilDeposits: [
          { name: 'Pétrole', probability: 0.45, location: [1, -0.5, 1] },
        ],
        gasDeposits: [
          { name: 'Gaz naturel', probability: 0.38, location: [-1, -0.8, 2] },
        ],
        faults: [
          { name: 'Faille principale', location: [3, 0, 0], risk: 'Moyen' },
        ],
      });
    } catch (err: unknown) {
      setError('Erreur lors de la création du modèle');
    } finally {
      setLoading(false);
    }
  };

  const handlePredictDeposits = async () => {
    setLoading(true);
    setError(null);
    
    try {
      // Simulation de prédiction
      await new Promise(resolve => setTimeout(resolve, 2000));
      // Les résultats sont déjà définis dans handleCreateModel
    } catch (err: unknown) {
      setError('Erreur lors de la prédiction');
    } finally {
      setLoading(false);
    }
  };

  const pieData = [
    { name: 'Cuivre', value: 35, color: '#FF6B35' },
    { name: 'Or', value: 25, color: '#FFD700' },
    { name: 'Argent', value: 20, color: '#C0C0C0' },
    { name: 'Zinc', value: 15, color: '#7F8C8D' },
    { name: 'Autres', value: 5, color: '#95A5A6' },
  ];

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h3" component="h1" gutterBottom sx={{ textAlign: 'center', mb: 4 }}>
        Modélisation 3D Prédictive du Sous-sol
      </Typography>
      
      {error && (
        <Alert severity="error" sx={{ mb: 3 }}>
          {error}
        </Alert>
      )}

      <Grid container spacing={3}>
        {/* Contrôles */}
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Paramètres du Modèle
              </Typography>
              
              <Box sx={{ mb: 3 }}>
                <Typography gutterBottom>
                  Résolution: {resolution}m
                </Typography>
                <Slider
                  value={resolution}
                  onChange={(e, value) => setResolution(value as number)}
                  min={1}
                  max={50}
                  step={1}
                  marks={[
                    { value: 1, label: '1m' },
                    { value: 10, label: '10m' },
                    { value: 25, label: '25m' },
                    { value: 50, label: '50m' },
                  ]}
                />
              </Box>

              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Type de données</InputLabel>
                <Select defaultValue="all">
                  <MenuItem value="all">Toutes les données</MenuItem>
                  <MenuItem value="seismic">Sismique uniquement</MenuItem>
                  <MenuItem value="geophysical">Géophysique uniquement</MenuItem>
                  <MenuItem value="satellite">Satellite uniquement</MenuItem>
                </Select>
              </FormControl>

              <Box sx={{ mb: 3 }}>
                <Typography gutterBottom>
                  Affichage des éléments
                </Typography>
                <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                  <Box sx={{ display: 'flex', alignItems: 'center' }}>
                    <input
                      type="checkbox"
                      checked={showDeposits}
                      onChange={(e) => setShowDeposits(e.target.checked)}
                      style={{ marginRight: 8 }}
                    />
                    <Typography variant="body2">Gisements minéraux</Typography>
                  </Box>
                  <Box sx={{ display: 'flex', alignItems: 'center' }}>
                    <input
                      type="checkbox"
                      checked={showFaults}
                      onChange={(e) => setShowFaults(e.target.checked)}
                      style={{ marginRight: 8 }}
                    />
                    <Typography variant="body2">Failles</Typography>
                  </Box>
                </Box>
              </Box>

              <Button
                variant="contained"
                startIcon={<ThreeDRotation />}
                onClick={handleCreateModel}
                disabled={loading}
                fullWidth
                sx={{ mb: 2 }}
              >
                {loading ? 'Création...' : 'Créer le Modèle 3D'}
              </Button>

              <Button
                variant="outlined"
                startIcon={<PlayArrow />}
                onClick={handlePredictDeposits}
                disabled={loading || !modelCreated}
                fullWidth
              >
                Prédire les Gisements
              </Button>
            </CardContent>
          </Card>

          {/* Résultats de prédiction */}
          {predictionResults && (
            <Card sx={{ mt: 3 }}>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Résultats de Prédiction
                </Typography>
                
                <Box sx={{ mb: 2 }}>
                  <Typography variant="subtitle2" gutterBottom>
                    Gisements Minéraux
                  </Typography>
                  {predictionResults.mineralDeposits.map((deposit: any, index: number) => (
                    <Box key={index} sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                      <Typography variant="body2">{deposit.name}</Typography>
                      <Chip
                        label={`${(deposit.probability * 100).toFixed(0)}%`}
                        color={deposit.probability > 0.7 ? 'success' : deposit.probability > 0.5 ? 'warning' : 'default'}
                        size="small"
                      />
                    </Box>
                  ))}
                </Box>

                <Box sx={{ mb: 2 }}>
                  <Typography variant="subtitle2" gutterBottom>
                    Gisements Pétroliers
                  </Typography>
                  {predictionResults.oilDeposits.map((deposit: any, index: number) => (
                    <Box key={index} sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                      <Typography variant="body2">{deposit.name}</Typography>
                      <Chip
                        label={`${(deposit.probability * 100).toFixed(0)}%`}
                        color={deposit.probability > 0.7 ? 'success' : deposit.probability > 0.5 ? 'warning' : 'default'}
                        size="small"
                      />
                    </Box>
                  ))}
                </Box>

                <Box sx={{ mb: 2 }}>
                  <Typography variant="subtitle2" gutterBottom>
                    Gisements de Gaz
                  </Typography>
                  {predictionResults.gasDeposits.map((deposit: any, index: number) => (
                    <Box key={index} sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                      <Typography variant="body2">{deposit.name}</Typography>
                      <Chip
                        label={`${(deposit.probability * 100).toFixed(0)}%`}
                        color={deposit.probability > 0.7 ? 'success' : deposit.probability > 0.5 ? 'warning' : 'default'}
                        size="small"
                      />
                    </Box>
                  ))}
                </Box>

                <Box>
                  <Typography variant="subtitle2" gutterBottom>
                    Failles Détectées
                  </Typography>
                  {predictionResults.faults.map((fault: any, index: number) => (
                    <Box key={index} sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                      <Typography variant="body2">{fault.name}</Typography>
                      <Chip
                        label={fault.risk}
                        color={fault.risk === 'Élevé' ? 'error' : fault.risk === 'Moyen' ? 'warning' : 'success'}
                        size="small"
                      />
                    </Box>
                  ))}
                </Box>
              </CardContent>
            </Card>
          )}
        </Grid>

        {/* Visualisation */}
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Visualisation des Données Géologiques
              </Typography>
              
              <Box sx={{ height: 400, backgroundColor: '#f5f5f5', borderRadius: 1, mb: 2, p: 2 }}>
                <Typography variant="body1" color="text.secondary" sx={{ textAlign: 'center', mt: 10 }}>
                  {modelCreated ? 'Modèle 3D créé avec succès' : 'Cliquez sur "Créer le Modèle 3D" pour commencer'}
                </Typography>
                {modelCreated && (
                  <Box sx={{ display: 'flex', justifyContent: 'center', mt: 2 }}>
                    <Box sx={{ 
                      width: 200, 
                      height: 150, 
                      backgroundColor: '#8B4513', 
                      borderRadius: 1,
                      position: 'relative',
                      overflow: 'hidden'
                    }}>
                      {/* Représentation simplifiée du modèle 3D */}
                      <Box sx={{
                        position: 'absolute',
                        top: 20,
                        left: 20,
                        width: 20,
                        height: 20,
                        backgroundColor: showDeposits ? '#FFD700' : 'transparent',
                        borderRadius: '50%'
                      }} />
                      <Box sx={{
                        position: 'absolute',
                        top: 40,
                        right: 30,
                        width: 15,
                        height: 15,
                        backgroundColor: showDeposits ? '#C0C0C0' : 'transparent',
                        borderRadius: '50%'
                      }} />
                      <Box sx={{
                        position: 'absolute',
                        bottom: 30,
                        left: '50%',
                        width: 1,
                        height: 60,
                        backgroundColor: showFaults ? '#000000' : 'transparent',
                        transform: 'translateX(-50%)'
                      }} />
                    </Box>
                  </Box>
                )}
              </Box>
              
              <Box sx={{ mt: 2, display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                <Chip
                  icon={<Visibility />}
                  label="Gisements minéraux"
                  color={showDeposits ? 'primary' : 'default'}
                  onClick={() => setShowDeposits(!showDeposits)}
                />
                <Chip
                  icon={<Visibility />}
                  label="Failles"
                  color={showFaults ? 'primary' : 'default'}
                  onClick={() => setShowFaults(!showFaults)}
                />
              </Box>
            </CardContent>
          </Card>

          {/* Graphique de distribution */}
          {predictionResults && (
            <Card sx={{ mt: 3 }}>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Distribution des Gisements
                </Typography>
                <ResponsiveContainer width="100%" height={300}>
                  <PieChart>
                    <Pie
                      data={pieData}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                      outerRadius={80}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {pieData.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
              </CardContent>
            </Card>
          )}
        </Grid>
      </Grid>

      {/* Informations sur le modèle */}
      {modelCreated && (
        <Card sx={{ mt: 3 }}>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              Informations du Modèle
            </Typography>
            <Grid container spacing={2}>
              <Grid item xs={12} sm={6} md={3}>
                <Typography variant="body2" color="text.secondary">
                  Résolution
                </Typography>
                <Typography variant="h6">
                  {resolution}m
                </Typography>
              </Grid>
              <Grid item xs={12} sm={6} md={3}>
                <Typography variant="body2" color="text.secondary">
                  Volume analysé
                </Typography>
                <Typography variant="h6">
                  1000 km³
                </Typography>
              </Grid>
              <Grid item xs={12} sm={6} md={3}>
                <Typography variant="body2" color="text.secondary">
                  Qualité du modèle
                </Typography>
                <Typography variant="h6" color="success.main">
                  Élevée
                </Typography>
              </Grid>
              <Grid item xs={12} sm={6} md={3}>
                <Typography variant="body2" color="text.secondary">
                  Confiance globale
                </Typography>
                <Typography variant="h6">
                  87.5%
                </Typography>
              </Grid>
            </Grid>
          </CardContent>
        </Card>
      )}
    </Container>
  );
};

export default Modeling3DPage;