import React, { useState, useRef } from 'react';
import {
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  Button,
  Box,
  Tabs,
  Tab,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  TextField,
  Slider,
  Chip,
  Alert,
  CircularProgress,
  LinearProgress,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Divider,
} from '@mui/material';
import {
  Analytics,
  Science,
  Satellite,
  Description,
  TrendingUp,
  Warning,
  CheckCircle,
  Error,
  Info,
  Upload,
  Download,
  PlayArrow,
  Settings,
  Assessment,
  Terrain,
  LocalGasStation,
  Water,
  Diamond,
} from '@mui/icons-material';
import GeologicalAnalyzer from '../components/geological/GeologicalAnalyzer';
import GeologicalMap from '../components/geological/GeologicalMap';
import GeologicalDataManager from '../components/data/GeologicalDataManager';
import ExportManager from '../components/export/ExportManager';
import GeologicalChart from '../components/geological/GeologicalChart';
import GeologicalCard from '../components/geological/GeologicalCard';

interface TabPanelProps {
  children?: React.ReactNode;
  index: number;
  value: number;
}

function TabPanel(props: TabPanelProps) {
  const { children, value, index, ...other } = props;
  return (
    <div
      role="tabpanel"
      hidden={value !== index}
      id={`analysis-tabpanel-${index}`}
      aria-labelledby={`analysis-tab-${index}`}
      {...other}
    >
      {value === index && <Box sx={{ p: 3 }}>{children}</Box>}
    </div>
  );
}

const MultimodalAnalysisPage: React.FC = () => {
  const [tabValue, setTabValue] = useState(0);
  const [analyzing, setAnalyzing] = useState(false);
  const [analysisResults, setAnalysisResults] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const analysisRef = useRef<HTMLDivElement>(null);

  // Données simulées pour l'analyse
  const analysisData = [
    {
      id: '1',
      type: 'seismic' as const,
      timestamp: '2024-01-15T10:30:00Z',
      location: [45.123, -73.456] as [number, number],
      depth: 0,
      values: {
        frequency: 50,
        amplitude: 0.85,
        velocity: 3200,
        density: 2.65,
      },
      quality: 0.92,
      confidence: 0.88,
    },
    {
      id: '2',
      type: 'geophysical' as const,
      timestamp: '2024-01-16T14:20:00Z',
      location: [45.125, -73.458] as [number, number],
      depth: 0,
      values: {
        magnetic: 45000,
        gravity: 9.81,
        resistivity: 150,
        conductivity: 0.0067,
      },
      quality: 0.85,
      confidence: 0.91,
    },
    {
      id: '3',
      type: 'satellite' as const,
      timestamp: '2024-01-17T09:15:00Z',
      location: [45.120, -73.460] as [number, number],
      depth: 0,
      values: {
        ndvi: 0.65,
        temperature: 22.5,
        moisture: 0.45,
        elevation: 150,
      },
      quality: 0.78,
      confidence: 0.82,
    },
    {
      id: '4',
      type: 'drilling' as const,
      timestamp: '2024-01-18T16:45:00Z',
      location: [45.124, -73.457] as [number, number],
      depth: 150,
      values: {
        recovery: 0.98,
        hardness: 6.5,
        porosity: 0.12,
        permeability: 0.05,
      },
      quality: 0.95,
      confidence: 0.94,
    },
  ];

  // Données pour la carte géologique
  const mapData = [
    {
      id: '1',
      name: 'Gisement de cuivre',
      type: 'mineral' as const,
      coordinates: [100, 200] as [number, number],
      depth: 150,
      confidence: 0.87,
      properties: { mineral: 'Cu', grade: '2.5%' },
    },
    {
      id: '2',
      name: 'Réservoir pétrolier',
      type: 'oil' as const,
      coordinates: [200, 300] as [number, number],
      depth: 300,
      confidence: 0.72,
      properties: { oil: '15M barils', API: 32 },
    },
    {
      id: '3',
      name: 'Aquifère',
      type: 'water' as const,
      coordinates: [150, 250] as [number, number],
      depth: 80,
      confidence: 0.95,
      properties: { volume: '500M litres', quality: 'potable' },
    },
    {
      id: '4',
      name: 'Faille principale',
      type: 'fault' as const,
      coordinates: [300, 100] as [number, number],
      depth: 0,
      confidence: 0.98,
      properties: { length: '2.5 km', direction: 'N45E' },
    },
  ];

  // Données pour les graphiques
  const correlationData = [
    { name: 'Densité vs Vitesse', correlation: 0.85, significance: 0.95 },
    { name: 'Résistivité vs Conductivité', correlation: -0.78, significance: 0.92 },
    { name: 'Magnétisme vs Gravité', correlation: 0.65, significance: 0.88 },
  ];

  const trendData = [
    { name: 'Q1', seismic: 45, geophysical: 32, satellite: 28, drilling: 12 },
    { name: 'Q2', seismic: 52, geophysical: 38, satellite: 35, drilling: 18 },
    { name: 'Q3', seismic: 48, geophysical: 35, satellite: 31, drilling: 15 },
    { name: 'Q4', seismic: 61, geophysical: 42, satellite: 38, drilling: 22 },
  ];

  const handleTabChange = (event: React.SyntheticEvent, newValue: number) => {
    setTabValue(newValue);
  };

  const handleAnalysis = async () => {
    setAnalyzing(true);
    setError(null);

    try {
      // Simulation d'analyse
      await new Promise(resolve => setTimeout(resolve, 3000));
      
      const mockResults = {
        correlations: correlationData,
        anomalies: [
          {
            id: 'A001',
            type: 'Anomalie magnétique',
            severity: 'high',
            description: 'Anomalie magnétique intense détectée',
            location: [100, 200],
            depth: 150,
          },
        ],
        trends: [
          { variable: 'Température', trend: 'increasing', rate: 0.5, confidence: 0.87 },
          { variable: 'Pression', trend: 'stable', rate: 0.1, confidence: 0.92 },
        ],
        predictions: [
          { variable: 'Densité', predictedValue: 2.65, confidence: 0.85, timeframe: '30 jours' },
        ],
        recommendations: [
          {
            type: 'drilling',
            priority: 'high',
            description: 'Forage recommandé pour confirmer l\'anomalie',
            location: [100, 200],
            depth: 150,
          },
        ],
      };

      setAnalysisResults(mockResults);
    } catch (err: unknown) {
      setError('Erreur lors de l\'analyse');
    } finally {
      setAnalyzing(false);
    }
  };

  const getTypeIcon = (type: string) => {
    switch (type) {
      case 'seismic': return <Terrain />;
      case 'geophysical': return <Science />;
      case 'satellite': return <Satellite />;
      case 'drilling': return <Diamond />;
      default: return <Analytics />;
    }
  };

  const getTypeColor = (type: string) => {
    switch (type) {
      case 'seismic': return 'primary';
      case 'geophysical': return 'secondary';
      case 'satellite': return 'info';
      case 'drilling': return 'warning';
      default: return 'default';
    }
  };

  return (
    <Container maxWidth="xl" sx={{ py: 4 }}>
      <Typography variant="h3" component="h1" gutterBottom sx={{ textAlign: 'center', mb: 4 }}>
        Analyse Multimodale des Données Géologiques
      </Typography>

      {error && (
        <Alert severity="error" sx={{ mb: 3 }}>
          {error}
        </Alert>
      )}

      <Box sx={{ borderBottom: 1, borderColor: 'divider', mb: 3 }}>
        <Tabs value={tabValue} onChange={handleTabChange} aria-label="analysis tabs">
          <Tab label="Données" icon={<Analytics />} />
          <Tab label="Analyse" icon={<Science />} />
          <Tab label="Carte" icon={<Terrain />} />
          <Tab label="Rapports" icon={<Assessment />} />
        </Tabs>
      </Box>

      <TabPanel value={tabValue} index={0}>
        <GeologicalDataManager onDataUpdate={(data) => console.log('Data updated:', data)} />
      </TabPanel>

      <TabPanel value={tabValue} index={1}>
        <Box ref={analysisRef}>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
            <Typography variant="h5" component="h2" sx={{ fontWeight: 600 }}>
              Analyse Géologique Avancée
            </Typography>
            <Box sx={{ display: 'flex', gap: 2 }}>
              <ExportManager
                targetRef={analysisRef}
                title="Analyse Multimodale"
                filename="analyse_multimodale"
              />
              <Button
                variant="contained"
                startIcon={<PlayArrow />}
                onClick={handleAnalysis}
                disabled={analyzing}
                sx={{ minWidth: 150 }}
              >
                {analyzing ? 'Analyse...' : 'Lancer l\'analyse'}
              </Button>
            </Box>
          </Box>

          {analyzing && (
            <Box sx={{ mb: 3 }}>
              <LinearProgress />
              <Typography variant="body2" color="text.secondary" sx={{ mt: 1, textAlign: 'center' }}>
                Analyse en cours... Veuillez patienter.
              </Typography>
            </Box>
          )}

          <Grid container spacing={3}>
            {/* Métriques des données */}
            <Grid item xs={12}>
              <Typography variant="h6" gutterBottom>
                Métriques des Données
              </Typography>
              <Grid container spacing={2}>
                {analysisData.map((data, index) => (
                  <Grid item xs={12} sm={6} md={3} key={index}>
                    <GeologicalCard
                      title={data.type.toUpperCase()}
                      value={data.confidence * 100}
                      unit="%"
                      confidence={data.confidence}
                      status={data.confidence > 0.8 ? 'high' : data.confidence > 0.6 ? 'medium' : 'low'}
                      description={`Qualité: ${Math.round(data.quality * 100)}%`}
                      icon={getTypeIcon(data.type)}
                      color={getTypeColor(data.type) as any}
                      tags={[data.type]}
                    />
                  </Grid>
                ))}
              </Grid>
            </Grid>

            {/* Graphiques d'analyse */}
            <Grid item xs={12} md={6}>
              <GeologicalChart
                title="Corrélations entre Variables"
                data={correlationData}
                type="bar"
                xKey="name"
                yKey="correlation"
                height={300}
                customColors={['#3f9ceb', '#2ecc71', '#f39c12']}
                description="Corrélations significatives entre les variables géologiques"
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <GeologicalChart
                title="Évolution des Analyses par Trimestre"
                data={trendData}
                type="line"
                xKey="name"
                yKey="seismic"
                height={300}
                description="Tendances des analyses multimodales"
              />
            </Grid>

            {/* Analyseur géologique */}
            {analysisResults && (
              <Grid item xs={12}>
                <GeologicalAnalyzer
                  data={analysisData}
                  onAnalysisComplete={(results) => setAnalysisResults(results)}
                />
              </Grid>
            )}
          </Grid>
        </Box>
      </TabPanel>

      <TabPanel value={tabValue} index={2}>
        <Box sx={{ mb: 3 }}>
          <Typography variant="h5" component="h2" sx={{ fontWeight: 600, mb: 2 }}>
            Carte Géologique Interactive
          </Typography>
          <GeologicalMap
            data={mapData}
            onFeatureClick={(feature) => console.log('Feature clicked:', feature)}
            onFeatureHover={(feature) => console.log('Feature hovered:', feature)}
            height={500}
          />
        </Box>
      </TabPanel>

      <TabPanel value={tabValue} index={3}>
        <Box>
          <Typography variant="h5" component="h2" sx={{ fontWeight: 600, mb: 3 }}>
            Rapports et Exports
          </Typography>
          
          <Grid container spacing={3}>
            <Grid item xs={12} md={6}>
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    Rapports Disponibles
                  </Typography>
                  <List>
                    <ListItem>
                      <ListItemIcon><Assessment /></ListItemIcon>
                      <ListItemText
                        primary="Rapport d'analyse multimodale"
                        secondary="Rapport complet des analyses effectuées"
                      />
                    </ListItem>
                    <ListItem>
                      <ListItemIcon><Science /></ListItemIcon>
                      <ListItemText
                        primary="Rapport technique détaillé"
                        secondary="Données techniques et métadonnées"
                      />
                    </ListItem>
                    <ListItem>
                      <ListItemIcon><Terrain /></ListItemIcon>
                      <ListItemText
                        primary="Rapport cartographique"
                        secondary="Cartes et visualisations géologiques"
                      />
                    </ListItem>
                  </List>
                </CardContent>
              </Card>
            </Grid>
            <Grid item xs={12} md={6}>
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    Formats d'Export
                  </Typography>
                  <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
                    <Chip label="PDF" color="primary" />
                    <Chip label="Excel" color="success" />
                    <Chip label="CSV" color="info" />
                    <Chip label="JSON" color="warning" />
                    <Chip label="KML" color="secondary" />
                    <Chip label="Shapefile" color="default" />
                  </Box>
                  <Divider sx={{ my: 2 }} />
                  <Button
                    variant="contained"
                    startIcon={<Download />}
                    fullWidth
                    sx={{ mt: 2 }}
                  >
                    Télécharger tous les rapports
                  </Button>
                </CardContent>
              </Card>
            </Grid>
          </Grid>
        </Box>
      </TabPanel>
    </Container>
  );
};

export default MultimodalAnalysisPage;