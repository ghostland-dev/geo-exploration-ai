import React, { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Grid,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Chip,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Checkbox,
  FormControlLabel,
  Alert,
  LinearProgress,
  Tabs,
  Tab,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Divider,
  Tooltip,
} from '@mui/material';
import {
  CloudUpload,
  CloudDownload,
  Delete,
  Edit,
  Visibility,
  Add,
  Search,
  FilterList,
  DataObject,
  Assessment,
  Science,
  Build,
  Warning,
  CheckCircle,
  Error,
  Info,
} from '@mui/icons-material';

interface GeologicalData {
  id: string;
  name: string;
  type: 'seismic' | 'geophysical' | 'satellite' | 'drilling' | 'laboratory';
  location: [number, number];
  depth: number;
  timestamp: string;
  quality: number;
  confidence: number;
  size: number;
  format: string;
  status: 'raw' | 'processed' | 'analyzed' | 'validated';
  metadata: Record<string, any>;
}

interface DataManagerProps {
  onDataUpdate?: (data: GeologicalData[]) => void;
}

const GeologicalDataManager: React.FC<DataManagerProps> = ({ onDataUpdate }) => {
  const [data, setData] = useState<GeologicalData[]>([]);
  const [filteredData, setFilteredData] = useState<GeologicalData[]>([]);
  const [selectedData, setSelectedData] = useState<GeologicalData[]>([]);
  const [tabValue, setTabValue] = useState(0);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingData, setEditingData] = useState<GeologicalData | null>(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [filters, setFilters] = useState({
    type: '',
    status: '',
    quality: 0,
    confidence: 0,
  });
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Données simulées
  useEffect(() => {
    const mockData: GeologicalData[] = [
      {
        id: '1',
        name: 'Données sismiques 3D - Zone A',
        type: 'seismic',
        location: [45.123, -73.456],
        depth: 0,
        timestamp: '2024-01-15T10:30:00Z',
        quality: 0.92,
        confidence: 0.88,
        size: 2.5,
        format: 'SEGY',
        status: 'processed',
        metadata: {
          frequency: '10-80 Hz',
          channels: 240,
          duration: '4.2s',
          sampleRate: '2ms',
        },
      },
      {
        id: '2',
        name: 'Profil magnétique - Ligne 1',
        type: 'geophysical',
        location: [45.125, -73.458],
        depth: 0,
        timestamp: '2024-01-16T14:20:00Z',
        quality: 0.85,
        confidence: 0.91,
        size: 0.8,
        format: 'ASCII',
        status: 'analyzed',
        metadata: {
          method: 'Magnetic',
          spacing: '50m',
          totalLength: '5.2km',
        },
      },
      {
        id: '3',
        name: 'Image satellite Landsat 8',
        type: 'satellite',
        location: [45.120, -73.460],
        depth: 0,
        timestamp: '2024-01-17T09:15:00Z',
        quality: 0.78,
        confidence: 0.82,
        size: 1.2,
        format: 'GeoTIFF',
        status: 'processed',
        metadata: {
          resolution: '30m',
          bands: 11,
          cloudCover: '5%',
        },
      },
      {
        id: '4',
        name: 'Carotte de forage BH-001',
        type: 'drilling',
        location: [45.124, -73.457],
        depth: 150,
        timestamp: '2024-01-18T16:45:00Z',
        quality: 0.95,
        confidence: 0.94,
        size: 0.3,
        format: 'Core Log',
        status: 'validated',
        metadata: {
          depth: '150m',
          recovery: '98%',
          lithology: 'Granite',
        },
      },
      {
        id: '5',
        name: 'Analyses géochimiques',
        type: 'laboratory',
        location: [45.122, -73.459],
        depth: 120,
        timestamp: '2024-01-19T11:30:00Z',
        quality: 0.89,
        confidence: 0.87,
        size: 0.1,
        format: 'Excel',
        status: 'analyzed',
        metadata: {
          elements: ['Cu', 'Au', 'Ag', 'Zn'],
          method: 'ICP-MS',
          samples: 25,
        },
      },
    ];
    setData(mockData);
    setFilteredData(mockData);
  }, []);

  useEffect(() => {
    let filtered = data;

    if (searchTerm) {
      filtered = filtered.filter(item =>
        item.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        item.type.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    if (filters.type) {
      filtered = filtered.filter(item => item.type === filters.type);
    }

    if (filters.status) {
      filtered = filtered.filter(item => item.status === filters.status);
    }

    if (filters.quality > 0) {
      filtered = filtered.filter(item => item.quality >= filters.quality);
    }

    if (filters.confidence > 0) {
      filtered = filtered.filter(item => item.confidence >= filters.confidence);
    }

    setFilteredData(filtered);
  }, [data, searchTerm, filters]);

  const handleTabChange = (event: React.SyntheticEvent, newValue: number) => {
    setTabValue(newValue);
  };

  const handleUpload = async (files: FileList) => {
    setUploading(true);
    setError(null);

    try {
      // Simulation d'upload
      await new Promise(resolve => setTimeout(resolve, 2000));

      const newData: GeologicalData[] = Array.from(files).map((file, index) => ({
        id: `new_${Date.now()}_${index}`,
        name: file.name,
        type: 'seismic', // Déterminé par l'extension ou la sélection utilisateur
        location: [45.123, -73.456],
        depth: 0,
        timestamp: new Date().toISOString(),
        quality: 0.8,
        confidence: 0.7,
        size: file.size / (1024 * 1024), // MB
        format: file.name.split('.').pop()?.toUpperCase() || 'UNKNOWN',
        status: 'raw',
        metadata: {},
      }));

      setData(prev => [...prev, ...newData]);
      onDataUpdate?.(data);
    } catch (err: unknown) {
      setError('Erreur lors de l\'upload des fichiers');
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = (id: string) => {
    setData(prev => prev.filter(item => item.id !== id));
  };

  const handleEdit = (data: GeologicalData) => {
    setEditingData(data);
    setDialogOpen(true);
  };

  const getTypeIcon = (type: string) => {
    switch (type) {
      case 'seismic': return <Assessment />;
      case 'geophysical': return <Science />;
      case 'satellite': return <DataObject />;
      case 'drilling': return <Build />;
      case 'laboratory': return <Science />;
      default: return <DataObject />;
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'raw': return 'default';
      case 'processed': return 'info';
      case 'analyzed': return 'success';
      case 'validated': return 'primary';
      default: return 'default';
    }
  };

  const getQualityColor = (quality: number) => {
    if (quality >= 0.9) return 'success';
    if (quality >= 0.7) return 'warning';
    return 'error';
  };

  const formatFileSize = (size: number) => {
    if (size < 1) return `${(size * 1024).toFixed(0)} KB`;
    return `${size.toFixed(1)} MB`;
  };

  const getDataStatistics = () => {
    const total = data.length;
    const byType = data.reduce((acc, item) => {
      acc[item.type] = (acc[item.type] || 0) + 1;
      return acc;
    }, {} as Record<string, number>);
    const byStatus = data.reduce((acc, item) => {
      acc[item.status] = (acc[item.status] || 0) + 1;
      return acc;
    }, {} as Record<string, number>);
    const avgQuality = data.reduce((sum, item) => sum + item.quality, 0) / total;
    const avgConfidence = data.reduce((sum, item) => sum + item.confidence, 0) / total;

    return { total, byType, byStatus, avgQuality, avgConfidence };
  };

  const stats = getDataStatistics();

  return (
    <Box>
      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
            <Typography variant="h6" component="h3" sx={{ fontWeight: 600 }}>
              Gestionnaire de Données Géologiques
            </Typography>
            <Box sx={{ display: 'flex', gap: 1 }}>
              <Button
                variant="outlined"
                startIcon={<CloudUpload />}
                component="label"
                disabled={uploading}
              >
                {uploading ? 'Upload...' : 'Upload'}
                <input
                  type="file"
                  multiple
                  hidden
                  onChange={(e) => e.target.files && handleUpload(e.target.files)}
                />
              </Button>
              <Button
                variant="outlined"
                startIcon={<CloudDownload />}
                disabled={selectedData.length === 0}
              >
                Télécharger ({selectedData.length})
              </Button>
            </Box>
          </Box>

          {error && (
            <Alert severity="error" sx={{ mb: 2 }}>
              {error}
            </Alert>
          )}

          <Tabs value={tabValue} onChange={handleTabChange} sx={{ mb: 2 }}>
            <Tab label="Données" icon={<DataObject />} />
            <Tab label="Statistiques" icon={<Assessment />} />
            <Tab label="Métadonnées" icon={<Science />} />
          </Tabs>

          {tabValue === 0 && (
            <Box>
              {/* Filtres et recherche */}
              <Box sx={{ display: 'flex', gap: 2, mb: 3, flexWrap: 'wrap' }}>
                <TextField
                  placeholder="Rechercher..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  size="small"
                  sx={{ minWidth: 200 }}
                  InputProps={{
                    startAdornment: <Search sx={{ mr: 1, color: 'text.secondary' }} />,
                  }}
                />
                <FormControl size="small" sx={{ minWidth: 120 }}>
                  <InputLabel>Type</InputLabel>
                  <Select
                    value={filters.type}
                    onChange={(e) => setFilters(prev => ({ ...prev, type: e.target.value }))}
                  >
                    <MenuItem value="">Tous</MenuItem>
                    <MenuItem value="seismic">Sismique</MenuItem>
                    <MenuItem value="geophysical">Géophysique</MenuItem>
                    <MenuItem value="satellite">Satellite</MenuItem>
                    <MenuItem value="drilling">Forage</MenuItem>
                    <MenuItem value="laboratory">Laboratoire</MenuItem>
                  </Select>
                </FormControl>
                <FormControl size="small" sx={{ minWidth: 120 }}>
                  <InputLabel>Statut</InputLabel>
                  <Select
                    value={filters.status}
                    onChange={(e) => setFilters(prev => ({ ...prev, status: e.target.value }))}
                  >
                    <MenuItem value="">Tous</MenuItem>
                    <MenuItem value="raw">Brut</MenuItem>
                    <MenuItem value="processed">Traité</MenuItem>
                    <MenuItem value="analyzed">Analysé</MenuItem>
                    <MenuItem value="validated">Validé</MenuItem>
                  </Select>
                </FormControl>
              </Box>

              {/* Tableau des données */}
              <TableContainer component={Paper}>
                <Table size="small">
                  <TableHead>
                    <TableRow>
                      <TableCell padding="checkbox">
                        <Checkbox
                          indeterminate={selectedData.length > 0 && selectedData.length < filteredData.length}
                          checked={filteredData.length > 0 && selectedData.length === filteredData.length}
                          onChange={(e) => {
                            if (e.target.checked) {
                              setSelectedData(filteredData);
                            } else {
                              setSelectedData([]);
                            }
                          }}
                        />
                      </TableCell>
                      <TableCell>Nom</TableCell>
                      <TableCell>Type</TableCell>
                      <TableCell>Statut</TableCell>
                      <TableCell>Qualité</TableCell>
                      <TableCell>Confiance</TableCell>
                      <TableCell>Taille</TableCell>
                      <TableCell>Date</TableCell>
                      <TableCell>Actions</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {filteredData.map((item) => (
                      <TableRow key={item.id} hover>
                        <TableCell padding="checkbox">
                          <Checkbox
                            checked={selectedData.some(selected => selected.id === item.id)}
                            onChange={(e) => {
                              if (e.target.checked) {
                                setSelectedData(prev => [...prev, item]);
                              } else {
                                setSelectedData(prev => prev.filter(selected => selected.id !== item.id));
                              }
                            }}
                          />
                        </TableCell>
                        <TableCell>
                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                            {getTypeIcon(item.type)}
                            <Typography variant="body2" sx={{ fontWeight: 500 }}>
                              {item.name}
                            </Typography>
                          </Box>
                        </TableCell>
                        <TableCell>
                          <Chip
                            label={item.type}
                            size="small"
                            color="primary"
                            variant="outlined"
                          />
                        </TableCell>
                        <TableCell>
                          <Chip
                            label={item.status}
                            size="small"
                            color={getStatusColor(item.status) as any}
                          />
                        </TableCell>
                        <TableCell>
                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                            <LinearProgress
                              variant="determinate"
                              value={item.quality * 100}
                              color={getQualityColor(item.quality) as any}
                              sx={{ width: 60, height: 6 }}
                            />
                            <Typography variant="caption">
                              {Math.round(item.quality * 100)}%
                            </Typography>
                          </Box>
                        </TableCell>
                        <TableCell>
                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                            <LinearProgress
                              variant="determinate"
                              value={item.confidence * 100}
                              color={getQualityColor(item.confidence) as any}
                              sx={{ width: 60, height: 6 }}
                            />
                            <Typography variant="caption">
                              {Math.round(item.confidence * 100)}%
                            </Typography>
                          </Box>
                        </TableCell>
                        <TableCell>{formatFileSize(item.size)}</TableCell>
                        <TableCell>
                          {new Date(item.timestamp).toLocaleDateString('fr-FR')}
                        </TableCell>
                        <TableCell>
                          <Box sx={{ display: 'flex', gap: 0.5 }}>
                            <Tooltip title="Voir">
                              <IconButton size="small">
                                <Visibility />
                              </IconButton>
                            </Tooltip>
                            <Tooltip title="Modifier">
                              <IconButton size="small" onClick={() => handleEdit(item)}>
                                <Edit />
                              </IconButton>
                            </Tooltip>
                            <Tooltip title="Supprimer">
                              <IconButton size="small" onClick={() => handleDelete(item.id)}>
                                <Delete />
                              </IconButton>
                            </Tooltip>
                          </Box>
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
            </Box>
          )}

          {tabValue === 1 && (
            <Grid container spacing={3}>
              <Grid item xs={12} md={6}>
                <Card>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Statistiques Générales
                    </Typography>
                    <List>
                      <ListItem>
                        <ListItemIcon><DataObject /></ListItemIcon>
                        <ListItemText
                          primary="Total des données"
                          secondary={`${stats.total} fichiers`}
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemIcon><Assessment /></ListItemIcon>
                        <ListItemText
                          primary="Qualité moyenne"
                          secondary={`${Math.round(stats.avgQuality * 100)}%`}
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemIcon><Science /></ListItemIcon>
                        <ListItemText
                          primary="Confiance moyenne"
                          secondary={`${Math.round(stats.avgConfidence * 100)}%`}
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
                      Répartition par Type
                    </Typography>
                    <List>
                      {Object.entries(stats.byType).map(([type, count]) => (
                        <ListItem key={type}>
                          <ListItemIcon>{getTypeIcon(type)}</ListItemIcon>
                          <ListItemText
                            primary={type}
                            secondary={`${count} fichiers`}
                          />
                        </ListItem>
                      ))}
                    </List>
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          )}

          {tabValue === 2 && (
            <Box>
              <Typography variant="h6" gutterBottom>
                Métadonnées des Données Sélectionnées
              </Typography>
              {selectedData.length === 0 ? (
                <Alert severity="info">
                  Sélectionnez des données pour voir leurs métadonnées
                </Alert>
              ) : (
                <Grid container spacing={2}>
                  {selectedData.map((item) => (
                    <Grid item xs={12} md={6} key={item.id}>
                      <Card>
                        <CardContent>
                          <Typography variant="h6" gutterBottom>
                            {item.name}
                          </Typography>
                          <Typography variant="body2" color="text.secondary" paragraph>
                            Type: {item.type} • Format: {item.format}
                          </Typography>
                          <Divider sx={{ my: 1 }} />
                          <Typography variant="subtitle2" gutterBottom>
                            Métadonnées:
                          </Typography>
                          {Object.entries(item.metadata).map(([key, value]) => (
                            <Typography key={key} variant="body2">
                              <strong>{key}:</strong> {String(value)}
                            </Typography>
                          ))}
                        </CardContent>
                      </Card>
                    </Grid>
                  ))}
                </Grid>
              )}
            </Box>
          )}
        </CardContent>
      </Card>

      {/* Dialog d'édition */}
      <Dialog open={dialogOpen} onClose={() => setDialogOpen(false)} maxWidth="md" fullWidth>
        <DialogTitle>
          Modifier les données
        </DialogTitle>
        <DialogContent>
          {editingData && (
            <Grid container spacing={2} sx={{ mt: 1 }}>
              <Grid item xs={12} md={6}>
                <TextField
                  fullWidth
                  label="Nom"
                  value={editingData.name}
                  onChange={(e) => setEditingData(prev => prev ? { ...prev, name: e.target.value } : null)}
                />
              </Grid>
              <Grid item xs={12} md={6}>
                <FormControl fullWidth>
                  <InputLabel>Type</InputLabel>
                  <Select
                    value={editingData.type}
                    onChange={(e) => setEditingData(prev => prev ? { ...prev, type: e.target.value as any } : null)}
                  >
                    <MenuItem value="seismic">Sismique</MenuItem>
                    <MenuItem value="geophysical">Géophysique</MenuItem>
                    <MenuItem value="satellite">Satellite</MenuItem>
                    <MenuItem value="drilling">Forage</MenuItem>
                    <MenuItem value="laboratory">Laboratoire</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
              <Grid item xs={12} md={6}>
                <TextField
                  fullWidth
                  label="Profondeur (m)"
                  type="number"
                  value={editingData.depth}
                  onChange={(e) => setEditingData(prev => prev ? { ...prev, depth: Number(e.target.value) } : null)}
                />
              </Grid>
              <Grid item xs={12} md={6}>
                <FormControl fullWidth>
                  <InputLabel>Statut</InputLabel>
                  <Select
                    value={editingData.status}
                    onChange={(e) => setEditingData(prev => prev ? { ...prev, status: e.target.value as any } : null)}
                  >
                    <MenuItem value="raw">Brut</MenuItem>
                    <MenuItem value="processed">Traité</MenuItem>
                    <MenuItem value="analyzed">Analysé</MenuItem>
                    <MenuItem value="validated">Validé</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
            </Grid>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setDialogOpen(false)}>
            Annuler
          </Button>
          <Button
            onClick={() => {
              if (editingData) {
                setData(prev => prev.map(item => item.id === editingData.id ? editingData : item));
                setDialogOpen(false);
              }
            }}
            variant="contained"
          >
            Sauvegarder
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default GeologicalDataManager;
