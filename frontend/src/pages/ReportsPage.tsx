import React, { useState } from 'react';
import {
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  Tabs,
  Tab,
  Box,
  Button,
  Paper,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Chip,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  CircularProgress,
} from '@mui/material';
import {
  Assessment,
  Analytics,
  ThreeDRotation,
  Build,
  Download,
  Print,
  Share,
  TrendingUp,
  Warning,
  CheckCircle,
} from '@mui/icons-material';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';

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
      id={`reports-tabpanel-${index}`}
      aria-labelledby={`reports-tab-${index}`}
      {...other}
    >
      {value === index && <Box sx={{ p: 3 }}>{children}</Box>}
    </div>
  );
}

const ReportsPage: React.FC = () => {
  const [tabValue, setTabValue] = useState(0);
  const [loading, setLoading] = useState(false);

  const handleTabChange = (event: React.SyntheticEvent, newValue: number) => {
    setTabValue(newValue);
  };

  const handleGenerateReport = async (reportType: string) => {
    setLoading(true);
    // Simulation de génération de rapport
    await new Promise(resolve => setTimeout(resolve, 2000));
    setLoading(false);
  };

  const handleExportReport = (format: string) => {
    // Simulation d'export
    console.log(`Exporting report as ${format}`);
  };

  // Données de démonstration
  const multimodalData = [
    { name: 'Sismique', confidence: 95, status: 'completed' },
    { name: 'Géophysique', confidence: 88, status: 'completed' },
    { name: 'Satellite', confidence: 92, status: 'completed' },
    { name: 'Textuelle', confidence: 85, status: 'completed' },
  ];

  const model3DData = [
    { name: 'Qualité du modèle', value: 87 },
    { name: 'Résolution', value: 10 },
    { name: 'Volume analysé', value: 1000 },
    { name: 'Gisements trouvés', value: 5 },
  ];

  const drillingData = [
    { name: 'Sites recommandés', value: 3 },
    { name: 'Coût total', value: 750000 },
    { name: 'ROI estimé', value: 24 },
    { name: 'Risque moyen', value: 15 },
  ];

  const pieData = [
    { name: 'Cuivre', value: 35, color: '#FF6B35' },
    { name: 'Or', value: 25, color: '#FFD700' },
    { name: 'Argent', value: 20, color: '#C0C0C0' },
    { name: 'Zinc', value: 15, color: '#7F8C8D' },
    { name: 'Autres', value: 5, color: '#95A5A6' },
  ];

  const reportTabs = [
    {
      label: 'Rapport Multimodal',
      icon: <Analytics />,
      content: (
        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Résumé de l'Analyse Multimodale
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                  Confiance globale: 90.5%
                </Typography>
                
                <List>
                  {multimodalData.map((item, index) => (
                    <ListItem key={index}>
                      <ListItemIcon>
                        <CheckCircle color="success" />
                      </ListItemIcon>
                      <ListItemText
                        primary={item.name}
                        secondary={`Confiance: ${item.confidence}%`}
                      />
                      <Chip
                        label={item.status}
                        color="success"
                        size="small"
                      />
                    </ListItem>
                  ))}
                </List>
              </CardContent>
            </Card>
          </Grid>
          
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Graphique de Confiance
                </Typography>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={multimodalData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="name" />
                    <YAxis />
                    <Tooltip />
                    <Bar dataKey="confidence" fill="#8884d8" />
                  </BarChart>
                </ResponsiveContainer>
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Recommandations Multimodales
                </Typography>
                <List>
                  <ListItem>
                    <ListItemIcon>
                      <CheckCircle color="success" />
                    </ListItemIcon>
                    <ListItemText primary="Zone A: Fort potentiel minéral détecté par toutes les méthodes" />
                  </ListItem>
                  <ListItem>
                    <ListItemIcon>
                      <Warning color="warning" />
                    </ListItemIcon>
                    <ListItemText primary="Zone B: Potentiel pétrolier modéré, nécessite des analyses complémentaires" />
                  </ListItem>
                  <ListItem>
                    <ListItemIcon>
                      <Warning color="error" />
                    </ListItemIcon>
                    <ListItemText primary="Zone C: Risque géologique élevé, éviter les forages profonds" />
                  </ListItem>
                </List>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      ),
    },
    {
      label: 'Rapport 3D',
      icon: <ThreeDRotation />,
      content: (
        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Informations du Modèle 3D
                </Typography>
                <TableContainer>
                  <Table size="small">
                    <TableBody>
                      {model3DData.map((item, index) => (
                        <TableRow key={index}>
                          <TableCell>{item.name}</TableCell>
                          <TableCell align="right">
                            {item.name === 'Volume analysé' ? `${item.value} km³` :
                             item.name === 'Résolution' ? `${item.value}m` :
                             item.name === 'Gisements trouvés' ? item.value :
                             `${item.value}%`}
                          </TableCell>
                        </TableRow>
                      ))}
                    </TableBody>
                  </Table>
                </TableContainer>
              </CardContent>
            </Card>
          </Grid>
          
          <Grid item xs={12} md={6}>
            <Card>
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
          </Grid>

          <Grid item xs={12}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Détails des Gisements Détectés
                </Typography>
                <TableContainer>
                  <Table>
                    <TableHead>
                      <TableRow>
                        <TableCell>Type</TableCell>
                        <TableCell>Probabilité</TableCell>
                        <TableCell>Profondeur</TableCell>
                        <TableCell>Volume estimé</TableCell>
                        <TableCell>Valeur estimée</TableCell>
                      </TableRow>
                    </TableHead>
                    <TableBody>
                      <TableRow>
                        <TableCell>Cuivre</TableCell>
                        <TableCell>87%</TableCell>
                        <TableCell>150m</TableCell>
                        <TableCell>2.5M tonnes</TableCell>
                        <TableCell>15M€</TableCell>
                      </TableRow>
                      <TableRow>
                        <TableCell>Or</TableCell>
                        <TableCell>72%</TableCell>
                        <TableCell>200m</TableCell>
                        <TableCell>50k onces</TableCell>
                        <TableCell>8M€</TableCell>
                      </TableRow>
                      <TableRow>
                        <TableCell>Argent</TableCell>
                        <TableCell>65%</TableCell>
                        <TableCell>180m</TableCell>
                        <TableCell>100k onces</TableCell>
                        <TableCell>2M€</TableCell>
                      </TableRow>
                    </TableBody>
                  </Table>
                </TableContainer>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      ),
    },
    {
      label: 'Rapport de Forage',
      icon: <Build />,
      content: (
        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Résumé de l'Optimisation
                </Typography>
                <List>
                  {drillingData.map((item, index) => (
                    <ListItem key={index}>
                      <ListItemText
                        primary={item.name}
                        secondary={item.name === 'Coût total' ? `${item.value.toLocaleString()}€` :
                                   item.name === 'ROI estimé' ? `${item.value}%` :
                                   item.name === 'Risque moyen' ? `${item.value}%` :
                                   item.value}
                      />
                    </ListItem>
                  ))}
                </List>
              </CardContent>
            </Card>
          </Grid>
          
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Analyse des Coûts
                </Typography>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={[
                    { name: 'Forage', value: 500000 },
                    { name: 'Équipement', value: 150000 },
                    { name: 'Personnel', value: 100000 },
                  ]}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="name" />
                    <YAxis />
                    <Tooltip formatter={(value) => [`${value}€`, 'Coût']} />
                    <Bar dataKey="value" fill="#82ca9d" />
                  </BarChart>
                </ResponsiveContainer>
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Sites de Forage Recommandés
                </Typography>
                <TableContainer>
                  <Table>
                    <TableHead>
                      <TableRow>
                        <TableCell>Site</TableCell>
                        <TableCell>Position</TableCell>
                        <TableCell>Profondeur</TableCell>
                        <TableCell>Potentiel</TableCell>
                        <TableCell>Coût</TableCell>
                        <TableCell>ROI</TableCell>
                        <TableCell>Priorité</TableCell>
                      </TableRow>
                    </TableHead>
                    <TableBody>
                      <TableRow>
                        <TableCell>Site 1</TableCell>
                        <TableCell>(100, 200)</TableCell>
                        <TableCell>150m</TableCell>
                        <TableCell>95%</TableCell>
                        <TableCell>250k€</TableCell>
                        <TableCell>35%</TableCell>
                        <TableCell>
                          <Chip label="Haute" color="success" size="small" />
                        </TableCell>
                      </TableRow>
                      <TableRow>
                        <TableCell>Site 2</TableCell>
                        <TableCell>(300, 150)</TableCell>
                        <TableCell>200m</TableCell>
                        <TableCell>87%</TableCell>
                        <TableCell>300k€</TableCell>
                        <TableCell>28%</TableCell>
                        <TableCell>
                          <Chip label="Haute" color="success" size="small" />
                        </TableCell>
                      </TableRow>
                      <TableRow>
                        <TableCell>Site 3</TableCell>
                        <TableCell>(500, 300)</TableCell>
                        <TableCell>120m</TableCell>
                        <TableCell>72%</TableCell>
                        <TableCell>200k€</TableCell>
                        <TableCell>22%</TableCell>
                        <TableCell>
                          <Chip label="Moyenne" color="warning" size="small" />
                        </TableCell>
                      </TableRow>
                    </TableBody>
                  </Table>
                </TableContainer>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      ),
    },
  ];

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h3" component="h1" gutterBottom sx={{ textAlign: 'center', mb: 4 }}>
        Rapports et Analyses
      </Typography>

      <Paper sx={{ width: '100%' }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', p: 2 }}>
          <Tabs
            value={tabValue}
            onChange={handleTabChange}
            variant="scrollable"
            scrollButtons="auto"
          >
            {reportTabs.map((tab, index) => (
              <Tab
                key={index}
                icon={tab.icon}
                label={tab.label}
                iconPosition="start"
              />
            ))}
          </Tabs>
          
          <Box sx={{ display: 'flex', gap: 1 }}>
            <Button
              variant="outlined"
              startIcon={<Download />}
              onClick={() => handleExportReport('PDF')}
            >
              PDF
            </Button>
            <Button
              variant="outlined"
              startIcon={<Download />}
              onClick={() => handleExportReport('Excel')}
            >
              Excel
            </Button>
            <Button
              variant="outlined"
              startIcon={<Print />}
              onClick={() => handleExportReport('Print')}
            >
              Imprimer
            </Button>
            <Button
              variant="outlined"
              startIcon={<Share />}
              onClick={() => handleExportReport('Share')}
            >
              Partager
            </Button>
          </Box>
        </Box>

        {reportTabs.map((tab, index) => (
          <TabPanel key={index} value={tabValue} index={index}>
            {loading && (
              <Box sx={{ display: 'flex', justifyContent: 'center', mb: 3 }}>
                <CircularProgress />
                <Typography sx={{ ml: 2 }}>Génération du rapport...</Typography>
              </Box>
            )}
            {tab.content}
          </TabPanel>
        ))}
      </Paper>
    </Container>
  );
};

export default ReportsPage;
