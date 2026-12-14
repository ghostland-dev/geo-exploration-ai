import React, { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Button,
  Chip,
  LinearProgress,
  Alert,
  Tabs,
  Tab,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Slider,
  Switch,
  FormControlLabel,
} from '@mui/material';
import {
  Analytics,
  Science,
  TrendingUp,
  Warning,
  CheckCircle,
  Error,
  Info,
} from '@mui/icons-material';
import GeologicalChart from './GeologicalChart';
import GeologicalCard from './GeologicalCard';

interface GeologicalAnalyzerProps {
  data: {
    id: string;
    type: 'seismic' | 'geophysical' | 'satellite' | 'drilling';
    timestamp: string;
    location: [number, number];
    depth: number;
    values: Record<string, number>;
    quality: number;
    confidence: number;
  }[];
  onAnalysisComplete?: (results: any) => void;
}

interface AnalysisResults {
  correlations: Array<{
    variable1: string;
    variable2: string;
    correlation: number;
    significance: number;
  }>;
  anomalies: Array<{
    id: string;
    type: string;
    severity: 'low' | 'medium' | 'high';
    description: string;
    location: [number, number];
    depth: number;
  }>;
  trends: Array<{
    variable: string;
    trend: 'increasing' | 'decreasing' | 'stable';
    rate: number;
    confidence: number;
  }>;
  predictions: Array<{
    variable: string;
    predictedValue: number;
    confidence: number;
    timeframe: string;
  }>;
  recommendations: Array<{
    type: 'drilling' | 'sampling' | 'monitoring' | 'avoidance';
    priority: 'high' | 'medium' | 'low';
    description: string;
    location?: [number, number];
    depth?: number;
  }>;
}

const GeologicalAnalyzer: React.FC<GeologicalAnalyzerProps> = ({
  data,
  onAnalysisComplete,
}) => {
  const [tabValue, setTabValue] = useState(0);
  const [analysisResults, setAnalysisResults] = useState<AnalysisResults | null>(null);
  const [analyzing, setAnalyzing] = useState(false);
  const [analysisOptions, setAnalysisOptions] = useState({
    correlationThreshold: 0.7,
    anomalyThreshold: 0.8,
    trendWindow: 30,
    predictionHorizon: 90,
    includeUncertainty: true,
    useMachineLearning: true,
  });

  const handleTabChange = (event: React.SyntheticEvent, newValue: number) => {
    setTabValue(newValue);
  };

  const runAnalysis = async () => {
    setAnalyzing(true);
    
    try {
      // Simulation d'analyse géologique avancée
      await new Promise(resolve => setTimeout(resolve, 3000));
      
      const mockResults: AnalysisResults = {
        correlations: [
          { variable1: 'Densité', variable2: 'Vitesse sismique', correlation: 0.85, significance: 0.95 },
          { variable1: 'Résistivité', variable2: 'Conductivité', correlation: -0.78, significance: 0.92 },
          { variable1: 'Magnétisme', variable2: 'Gravité', correlation: 0.65, significance: 0.88 },
        ],
        anomalies: [
          {
            id: 'A001',
            type: 'Anomalie magnétique',
            severity: 'high',
            description: 'Anomalie magnétique intense détectée à 150m de profondeur',
            location: [100, 200],
            depth: 150,
          },
          {
            id: 'A002',
            type: 'Anomalie de densité',
            severity: 'medium',
            description: 'Variation de densité significative dans la zone nord',
            location: [300, 150],
            depth: 200,
          },
        ],
        trends: [
          { variable: 'Température', trend: 'increasing', rate: 0.5, confidence: 0.87 },
          { variable: 'Pression', trend: 'stable', rate: 0.1, confidence: 0.92 },
          { variable: 'Conductivité', trend: 'decreasing', rate: -0.3, confidence: 0.78 },
        ],
        predictions: [
          { variable: 'Densité', predictedValue: 2.65, confidence: 0.85, timeframe: '30 jours' },
          { variable: 'Résistivité', predictedValue: 150, confidence: 0.78, timeframe: '60 jours' },
        ],
        recommendations: [
          {
            type: 'drilling',
            priority: 'high',
            description: 'Forage recommandé à la position (100, 200) pour confirmer l\'anomalie magnétique',
            location: [100, 200],
            depth: 150,
          },
          {
            type: 'sampling',
            priority: 'medium',
            description: 'Échantillonnage supplémentaire requis dans la zone de variation de densité',
            location: [300, 150],
            depth: 200,
          },
          {
            type: 'monitoring',
            priority: 'high',
            description: 'Surveillance continue de la température en raison de la tendance croissante',
          },
        ],
      };
      
      setAnalysisResults(mockResults);
      onAnalysisComplete?.(mockResults);
    } catch (error) {
      console.error('Erreur lors de l\'analyse:', error);
    } finally {
      setAnalyzing(false);
    }
  };

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'high': return 'error';
      case 'medium': return 'warning';
      case 'low': return 'info';
      default: return 'default';
    }
  };

  const getSeverityIcon = (severity: string) => {
    switch (severity) {
      case 'high': return <Error />;
      case 'medium': return <Warning />;
      case 'low': return <Info />;
      default: return <CheckCircle />;
    }
  };

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'high': return 'error';
      case 'medium': return 'warning';
      case 'low': return 'success';
      default: return 'default';
    }
  };

  const correlationData = analysisResults?.correlations.map(corr => ({
    name: `${corr.variable1} vs ${corr.variable2}`,
    correlation: Math.abs(corr.correlation),
    significance: corr.significance,
  })) || [];

  const anomalyData = analysisResults?.anomalies.map(anomaly => ({
    name: anomaly.type,
    severity: anomaly.severity,
    depth: anomaly.depth,
  })) || [];

  return (
    <Box>
      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
            <Typography variant="h6" component="h3" sx={{ fontWeight: 600 }}>
              Analyse Géologique Avancée
            </Typography>
            <Button
              variant="contained"
              startIcon={<Analytics />}
              onClick={runAnalysis}
              disabled={analyzing}
              sx={{ minWidth: 150 }}
            >
              {analyzing ? 'Analyse...' : 'Lancer l\'analyse'}
            </Button>
          </Box>

          {analyzing && (
            <Box sx={{ mb: 2 }}>
              <LinearProgress />
              <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                Analyse en cours... Veuillez patienter.
              </Typography>
            </Box>
          )}

          <Grid container spacing={2}>
            <Grid item xs={12} md={6}>
              <FormControl fullWidth size="small">
                <InputLabel>Seuil de corrélation</InputLabel>
                <Slider
                  value={analysisOptions.correlationThreshold}
                  onChange={(e, value) => setAnalysisOptions(prev => ({
                    ...prev,
                    correlationThreshold: value as number
                  }))}
                  min={0.1}
                  max={1}
                  step={0.1}
                  marks={[
                    { value: 0.1, label: '0.1' },
                    { value: 0.5, label: '0.5' },
                    { value: 1, label: '1.0' },
                  ]}
                />
              </FormControl>
            </Grid>
            <Grid item xs={12} md={6}>
              <FormControl fullWidth size="small">
                <InputLabel>Seuil d'anomalie</InputLabel>
                <Slider
                  value={analysisOptions.anomalyThreshold}
                  onChange={(e, value) => setAnalysisOptions(prev => ({
                    ...prev,
                    anomalyThreshold: value as number
                  }))}
                  min={0.1}
                  max={1}
                  step={0.1}
                  marks={[
                    { value: 0.1, label: '0.1' },
                    { value: 0.5, label: '0.5' },
                    { value: 1, label: '1.0' },
                  ]}
                />
              </FormControl>
            </Grid>
            <Grid item xs={12} md={6}>
              <FormControlLabel
                control={
                  <Switch
                    checked={analysisOptions.includeUncertainty}
                    onChange={(e) => setAnalysisOptions(prev => ({
                      ...prev,
                      includeUncertainty: e.target.checked
                    }))}
                  />
                }
                label="Inclure l'incertitude"
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <FormControlLabel
                control={
                  <Switch
                    checked={analysisOptions.useMachineLearning}
                    onChange={(e) => setAnalysisOptions(prev => ({
                      ...prev,
                      useMachineLearning: e.target.checked
                    }))}
                  />
                }
                label="Machine Learning"
              />
            </Grid>
          </Grid>
        </CardContent>
      </Card>

      {analysisResults && (
        <Box>
          <Tabs value={tabValue} onChange={handleTabChange} sx={{ mb: 3 }}>
            <Tab label="Corrélations" icon={<TrendingUp />} />
            <Tab label="Anomalies" icon={<Warning />} />
            <Tab label="Tendances" icon={<Science />} />
            <Tab label="Prédictions" icon={<Analytics />} />
            <Tab label="Recommandations" icon={<CheckCircle />} />
          </Tabs>

          {tabValue === 0 && (
            <Grid container spacing={3}>
              <Grid item xs={12} md={8}>
                <GeologicalChart
                  title="Corrélations entre variables"
                  data={correlationData}
                  type="bar"
                  xKey="name"
                  yKey="correlation"
                  height={300}
                  customColors={['#3f9ceb', '#2ecc71', '#f39c12']}
                />
              </Grid>
              <Grid item xs={12} md={4}>
                <Card>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Corrélations significatives
                    </Typography>
                    {analysisResults.correlations.map((corr, index) => (
                      <Box key={index} sx={{ mb: 2 }}>
                        <Typography variant="body2" sx={{ fontWeight: 600 }}>
                          {corr.variable1} ↔ {corr.variable2}
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Corrélation: {corr.correlation.toFixed(3)}
                        </Typography>
                        <br />
                        <Typography variant="caption" color="text.secondary">
                          Significativité: {corr.significance.toFixed(3)}
                        </Typography>
                        <LinearProgress
                          variant="determinate"
                          value={Math.abs(corr.correlation) * 100}
                          color={Math.abs(corr.correlation) > 0.7 ? 'success' : 'warning'}
                          sx={{ mt: 1 }}
                        />
                      </Box>
                    ))}
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          )}

          {tabValue === 1 && (
            <Grid container spacing={3}>
              <Grid item xs={12} md={8}>
                <GeologicalChart
                  title="Distribution des anomalies"
                  data={anomalyData}
                  type="pie"
                  xKey="name"
                  yKey="depth"
                  height={300}
                />
              </Grid>
              <Grid item xs={12} md={4}>
                <Card>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Anomalies détectées
                    </Typography>
                    {analysisResults.anomalies.map((anomaly, index) => (
                      <Alert
                        key={index}
                        severity={getSeverityColor(anomaly.severity) as any}
                        icon={getSeverityIcon(anomaly.severity)}
                        sx={{ mb: 2 }}
                      >
                        <Typography variant="subtitle2" sx={{ fontWeight: 600 }}>
                          {anomaly.type}
                        </Typography>
                        <Typography variant="body2">
                          {anomaly.description}
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Profondeur: {anomaly.depth}m
                        </Typography>
                      </Alert>
                    ))}
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          )}

          {tabValue === 2 && (
            <Grid container spacing={3}>
              {analysisResults.trends.map((trend, index) => (
                <Grid item xs={12} md={4} key={index}>
                  <GeologicalCard
                    title={trend.variable}
                    value={`${trend.rate > 0 ? '+' : ''}${trend.rate.toFixed(2)}`}
                    unit="/jour"
                    confidence={trend.confidence}
                    status={trend.trend === 'increasing' ? 'high' : trend.trend === 'decreasing' ? 'low' : 'medium'}
                    description={`Tendance ${trend.trend === 'increasing' ? 'croissante' : trend.trend === 'decreasing' ? 'décroissante' : 'stable'}`}
                    icon={<TrendingUp />}
                    color="info"
                  />
                </Grid>
              ))}
            </Grid>
          )}

          {tabValue === 3 && (
            <Grid container spacing={3}>
              {analysisResults.predictions.map((prediction, index) => (
                <Grid item xs={12} md={6} key={index}>
                  <GeologicalCard
                    title={`Prédiction ${prediction.variable}`}
                    value={prediction.predictedValue.toFixed(2)}
                    confidence={prediction.confidence}
                    description={`Prédiction pour ${prediction.timeframe}`}
                    icon={<Analytics />}
                    color="primary"
                  />
                </Grid>
              ))}
            </Grid>
          )}

          {tabValue === 4 && (
            <Grid container spacing={3}>
              {analysisResults.recommendations.map((rec, index) => (
                <Grid item xs={12} md={6} key={index}>
                  <Card>
                    <CardContent>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
                        <Chip
                          label={rec.type.toUpperCase()}
                          color={getPriorityColor(rec.priority) as any}
                          size="small"
                        />
                        <Chip
                          label={rec.priority.toUpperCase()}
                          color={getPriorityColor(rec.priority) as any}
                          size="small"
                        />
                      </Box>
                      <Typography variant="body2" sx={{ mb: 1 }}>
                        {rec.description}
                      </Typography>
                      {rec.location && (
                        <Typography variant="caption" color="text.secondary">
                          Position: ({rec.location[0]}, {rec.location[1]})
                        </Typography>
                      )}
                      {rec.depth && (
                        <Typography variant="caption" color="text.secondary">
                          Profondeur: {rec.depth}m
                        </Typography>
                      )}
                    </CardContent>
                  </Card>
                </Grid>
              ))}
            </Grid>
          )}
        </Box>
      )}
    </Box>
  );
};

export default GeologicalAnalyzer;
