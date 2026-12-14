import React, { useRef } from 'react';
import {
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  CardActions,
  Button,
  Box,
  Chip,
  Paper,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
} from '@mui/material';
import {
  Analytics,
  ThreeDRotation,
  Build,
  Assessment,
  CheckCircle,
  TrendingUp,
  Speed,
  Security,
  Diamond,
  LocalGasStation,
  Water,
  Terrain,
} from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';
import GeologicalCard from '../components/geological/GeologicalCard';
import GeologicalChart from '../components/geological/GeologicalChart';
import ExportManager from '../components/export/ExportManager';

const HomePage: React.FC = () => {
  const navigate = useNavigate();
  const dashboardRef = useRef<HTMLDivElement>(null);

  const features = [
    {
      title: 'Analyse Multimodale',
      description: 'Traitement et analyse de données sismiques, géophysiques, satellites et textuelles',
      icon: <Analytics sx={{ fontSize: 40, color: 'primary.main' }} />,
      path: '/multimodal',
      color: '#2ecc71',
    },
    {
      title: 'Modélisation 3D Prédictive',
      description: 'Reconstruction 3D du sous-sol et prédiction des gisements minéraux et pétroliers',
      icon: <ThreeDRotation sx={{ fontSize: 40, color: 'primary.main' }} />,
      path: '/modeling',
      color: '#9b59b6',
    },
    {
      title: 'Optimisation des Forages',
      description: 'Calcul des positions optimales de forage pour réduire les coûts exploratoires',
      icon: <Build sx={{ fontSize: 40, color: 'primary.main' }} />,
      path: '/drilling',
      color: '#f39c12',
    },
    {
      title: 'Rapports Intelligents',
      description: 'Génération automatique de rapports détaillés et recommandations personnalisées',
      icon: <Assessment sx={{ fontSize: 40, color: 'primary.main' }} />,
      path: '/reports',
      color: '#e74c3c',
    },
  ];

  // Données pour les graphiques
  const mineralData = [
    { name: 'Cuivre', value: 35, color: '#B87333' },
    { name: 'Or', value: 25, color: '#FFD700' },
    { name: 'Argent', value: 20, color: '#C0C0C0' },
    { name: 'Zinc', value: 15, color: '#7F8C8D' },
    { name: 'Autres', value: 5, color: '#95A5A6' },
  ];

  const explorationData = [
    { name: 'Q1', seismic: 45, drilling: 12, analysis: 78 },
    { name: 'Q2', seismic: 52, drilling: 18, analysis: 85 },
    { name: 'Q3', seismic: 48, drilling: 15, analysis: 82 },
    { name: 'Q4', seismic: 61, drilling: 22, analysis: 91 },
  ];

  const geologicalFeatures = [
    {
      name: 'Gisement de cuivre',
      type: 'mineral',
      confidence: 0.87,
      depth: 150,
      value: '2.5M tonnes',
      icon: <Diamond />,
    },
    {
      name: 'Réservoir pétrolier',
      type: 'oil',
      confidence: 0.72,
      depth: 300,
      value: '15M barils',
      icon: <LocalGasStation />,
    },
    {
      name: 'Aquifère',
      type: 'water',
      confidence: 0.95,
      depth: 80,
      value: '500M litres',
      icon: <Water />,
    },
    {
      name: 'Faille principale',
      type: 'fault',
      confidence: 0.98,
      depth: 0,
      value: '2.5 km',
      icon: <Terrain />,
    },
  ];

  const benefits = [
    'Réduction des coûts d\'exploration de 30-50%',
    'Amélioration de la précision de localisation des gisements',
    'Optimisation des campagnes de forage',
    'Analyse en temps réel des données géologiques',
    'Interface intuitive et moderne',
    'Rapports automatisés et personnalisés',
  ];

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      {/* En-tête principal */}
      <Box sx={{ textAlign: 'center', mb: 6 }}>
        <Typography
          variant="h2"
          component="h1"
          gutterBottom
          sx={{
            background: 'linear-gradient(45deg, #1e3c72 30%, #2a5298 90%)',
            backgroundClip: 'text',
            WebkitBackgroundClip: 'text',
            WebkitTextFillColor: 'transparent',
            fontWeight: 700,
          }}
        >
          Exploration Géologique et Minière Avancée
        </Typography>
        <Typography
          variant="h5"
          color="text.secondary"
          sx={{ mb: 4, maxWidth: 800, mx: 'auto' }}
        >
          Système d'IA pour l'analyse multimodale et la modélisation 3D prédictive du sous-sol
        </Typography>
        <Chip
          label="Powered by AI"
          color="primary"
          sx={{ fontSize: '1rem', py: 2, px: 3 }}
        />
      </Box>

      {/* Métriques principales avec nouveaux composants */}
      <Grid container spacing={3} sx={{ mb: 6 }}>
        <Grid item xs={12} sm={6} md={3}>
          <GeologicalCard
            title="Précision"
            value="95.2"
            unit="%"
            change="+2.1%"
            confidence={0.952}
            status="high"
            trend="up"
            icon={<TrendingUp />}
            color="success"
            description="Précision moyenne des analyses géologiques"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <GeologicalCard
            title="Analyses"
            value="1,247"
            change="+156"
            confidence={0.98}
            status="high"
            trend="up"
            icon={<Analytics />}
            color="primary"
            description="Nombre total d'analyses effectuées"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <GeologicalCard
            title="Temps moyen"
            value="2.3"
            unit="s"
            change="-0.5s"
            confidence={0.89}
            status="high"
            trend="down"
            icon={<Speed />}
            color="info"
            description="Temps de traitement moyen"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <GeologicalCard
            title="Sécurité"
            value="99.9"
            unit="%"
            change="+0.1%"
            confidence={0.999}
            status="high"
            trend="up"
            icon={<Security />}
            color="success"
            description="Taux de sécurité des opérations"
          />
        </Grid>
      </Grid>

      {/* Fonctionnalités principales */}
      <Typography variant="h3" component="h2" gutterBottom sx={{ textAlign: 'center', mb: 4 }}>
        Fonctionnalités Principales
      </Typography>
      <Grid container spacing={4} sx={{ mb: 6 }}>
        {features.map((feature, index) => (
          <Grid item xs={12} md={6} key={index}>
            <Card
              sx={{
                height: '100%',
                display: 'flex',
                flexDirection: 'column',
                transition: 'transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out',
                '&:hover': {
                  transform: 'translateY(-4px)',
                  boxShadow: '0 8px 25px rgba(0,0,0,0.15)',
                },
              }}
            >
              <CardContent sx={{ flexGrow: 1 }}>
                <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                  {feature.icon}
                  <Typography variant="h5" component="h3" sx={{ ml: 2, fontWeight: 600 }}>
                    {feature.title}
                  </Typography>
                </Box>
                <Typography variant="body1" color="text.secondary">
                  {feature.description}
                </Typography>
              </CardContent>
              <CardActions>
                <Button
                  size="large"
                  onClick={() => navigate(feature.path)}
                  sx={{
                    backgroundColor: feature.color,
                    color: 'white',
                    '&:hover': {
                      backgroundColor: feature.color,
                      opacity: 0.9,
                    },
                  }}
                >
                  Explorer
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Section de visualisation des données */}
      <Box ref={dashboardRef} sx={{ mb: 6 }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
          <Typography variant="h3" component="h2" sx={{ fontWeight: 600 }}>
            Tableau de Bord Géologique
          </Typography>
          <ExportManager
            targetRef={dashboardRef}
            title="Tableau de Bord Géologique"
            filename="geological_dashboard"
          />
        </Box>

        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <GeologicalChart
              title="Distribution des Minéraux"
              data={mineralData}
              type="pie"
              xKey="name"
              yKey="value"
              height={300}
              customColors={mineralData.map(item => item.color)}
              description="Répartition des types de minéraux détectés"
            />
          </Grid>
          <Grid item xs={12} md={6}>
            <GeologicalChart
              title="Activité d'Exploration par Trimestre"
              data={explorationData}
              type="bar"
              xKey="name"
              yKey="seismic"
              height={300}
              description="Évolution des activités d'exploration"
            />
          </Grid>
        </Grid>

        <Grid container spacing={3} sx={{ mt: 2 }}>
          {geologicalFeatures.map((feature, index) => (
            <Grid item xs={12} sm={6} md={3} key={index}>
              <GeologicalCard
                title={feature.name}
                value={feature.value}
                confidence={feature.confidence}
                status={feature.confidence > 0.8 ? 'high' : feature.confidence > 0.6 ? 'medium' : 'low'}
                description={`Profondeur: ${feature.depth}m`}
                icon={feature.icon}
                color="primary"
                tags={[feature.type]}
              />
            </Grid>
          ))}
        </Grid>
      </Box>

      {/* Avantages */}
      <Grid container spacing={4}>
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 4, height: '100%' }}>
            <Typography variant="h4" component="h3" gutterBottom sx={{ fontWeight: 600 }}>
              Avantages du Système
            </Typography>
            <List>
              {benefits.map((benefit, index) => (
                <ListItem key={index} sx={{ px: 0 }}>
                  <ListItemIcon>
                    <CheckCircle color="success" />
                  </ListItemIcon>
                  <ListItemText primary={benefit} />
                </ListItem>
              ))}
            </List>
          </Paper>
        </Grid>
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 4, height: '100%' }}>
            <Typography variant="h4" component="h3" gutterBottom sx={{ fontWeight: 600 }}>
              Technologies Utilisées
            </Typography>
            <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1, mt: 2 }}>
              {[
                'PyTorch',
                'Transformers',
                'scikit-learn',
                'GeoPandas',
                'PyVista',
                'Three.js',
                'React',
                'FastAPI',
              ].map((tech) => (
                <Chip
                  key={tech}
                  label={tech}
                  variant="outlined"
                  color="primary"
                  sx={{ mb: 1 }}
                />
              ))}
            </Box>
          </Paper>
        </Grid>
      </Grid>

      {/* Call to Action */}
      <Box sx={{ textAlign: 'center', mt: 6 }}>
        <Typography variant="h4" component="h3" gutterBottom sx={{ fontWeight: 600 }}>
          Prêt à commencer ?
        </Typography>
        <Typography variant="body1" color="text.secondary" sx={{ mb: 4 }}>
          Découvrez comment notre système peut optimiser vos campagnes d'exploration
        </Typography>
        <Button
          variant="contained"
          size="large"
          onClick={() => navigate('/multimodal')}
          sx={{
            py: 2,
            px: 4,
            fontSize: '1.1rem',
            fontWeight: 600,
          }}
        >
          Commencer l'Analyse
        </Button>
      </Box>
    </Container>
  );
};

export default HomePage;
