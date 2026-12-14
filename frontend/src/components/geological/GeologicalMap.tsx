import React, { useState, useRef, useEffect } from 'react';
import {
  Box,
  Paper,
  Typography,
  IconButton,
  Tooltip,
  Chip,
  Slider,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Grid,
  Card,
  CardContent,
} from '@mui/material';
import {
  ZoomIn,
  ZoomOut,
  RotateLeft,
  Layers,
  LocationOn,
  Terrain,
  Water,
  LocalGasStation,
  Diamond,
  Build,
} from '@mui/icons-material';

interface GeologicalMapProps {
  data: {
    id: string;
    name: string;
    type: 'mineral' | 'oil' | 'gas' | 'water' | 'fault' | 'fold';
    coordinates: [number, number];
    depth: number;
    confidence: number;
    properties: Record<string, any>;
  }[];
  onFeatureClick?: (feature: any) => void;
  onFeatureHover?: (feature: any) => void;
  showLayers?: boolean;
  showControls?: boolean;
  height?: number;
}

const GeologicalMap: React.FC<GeologicalMapProps> = ({
  data,
  onFeatureClick,
  onFeatureHover,
  showLayers = true,
  showControls = true,
  height = 400,
}) => {
  const [zoom, setZoom] = useState(1);
  const [rotation, setRotation] = useState(0);
  const [visibleLayers, setVisibleLayers] = useState({
    mineral: true,
    oil: true,
    gas: true,
    water: true,
    fault: true,
    fold: true,
  });
  const [selectedFeature, setSelectedFeature] = useState<any>(null);
  const [hoveredFeature, setHoveredFeature] = useState<any>(null);
  const mapRef = useRef<HTMLDivElement>(null);

  const getFeatureIcon = (type: string) => {
    switch (type) {
      case 'mineral': return <Diamond />;
      case 'oil': return <LocalGasStation />;
      case 'gas': return <LocalGasStation />;
      case 'water': return <Water />;
      case 'fault': return <Terrain />;
      case 'fold': return <Layers />;
      default: return <LocationOn />;
    }
  };

  const getFeatureColor = (type: string) => {
    switch (type) {
      case 'mineral': return '#FFD700';
      case 'oil': return '#000000';
      case 'gas': return '#00FF00';
      case 'water': return '#0066CC';
      case 'fault': return '#FF0000';
      case 'fold': return '#0000FF';
      default: return '#666666';
    }
  };

  const handleFeatureClick = (feature: any) => {
    setSelectedFeature(feature);
    onFeatureClick?.(feature);
  };

  const handleFeatureHover = (feature: any) => {
    setHoveredFeature(feature);
    onFeatureHover?.(feature);
  };

  const handleZoomChange = (event: Event, newValue: number | number[]) => {
    setZoom(newValue as number);
  };

  const handleRotationChange = (event: Event, newValue: number | number[]) => {
    setRotation(newValue as number);
  };

  const toggleLayer = (layer: string) => {
    setVisibleLayers(prev => ({
      ...prev,
      [layer as keyof typeof prev]: !prev[layer as keyof typeof prev],
    }));
  };

  const resetView = () => {
    setZoom(1);
    setRotation(0);
  };

  const filteredData = data.filter(feature => visibleLayers[feature.type as keyof typeof visibleLayers]);

  return (
    <Paper sx={{ p: 2, height: '100%' }}>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
        <Typography variant="h6" component="h3" sx={{ fontWeight: 600 }}>
          Carte Géologique Interactive
        </Typography>
        
        {showControls && (
          <Box sx={{ display: 'flex', gap: 1 }}>
            <Tooltip title="Zoom avant">
              <IconButton size="small" onClick={() => setZoom(prev => Math.min(prev + 0.1, 3))}>
                <ZoomIn />
              </IconButton>
            </Tooltip>
            <Tooltip title="Zoom arrière">
              <IconButton size="small" onClick={() => setZoom(prev => Math.max(prev - 0.1, 0.1))}>
                <ZoomOut />
              </IconButton>
            </Tooltip>
            <Tooltip title="Réinitialiser">
              <IconButton size="small" onClick={resetView}>
                <RotateLeft />
              </IconButton>
            </Tooltip>
          </Box>
        )}
      </Box>

      <Grid container spacing={2}>
        <Grid item xs={12} md={8}>
          <Box
            ref={mapRef}
            sx={{
              height: height,
              backgroundColor: '#f5f5f5',
              borderRadius: 1,
              position: 'relative',
              overflow: 'hidden',
              border: '1px solid #e0e0e0',
              transform: `scale(${zoom}) rotate(${rotation}deg)`,
              transformOrigin: 'center center',
              transition: 'transform 0.3s ease-in-out',
            }}
          >
            {/* Grille de fond */}
            <Box
              sx={{
                position: 'absolute',
                top: 0,
                left: 0,
                right: 0,
                bottom: 0,
                backgroundImage: `
                  linear-gradient(rgba(0,0,0,0.1) 1px, transparent 1px),
                  linear-gradient(90deg, rgba(0,0,0,0.1) 1px, transparent 1px)
                `,
                backgroundSize: '20px 20px',
              }}
            />

            {/* Features géologiques */}
            {filteredData.map((feature) => (
              <Box
                key={feature.id}
                onClick={() => handleFeatureClick(feature)}
                onMouseEnter={() => handleFeatureHover(feature)}
                onMouseLeave={() => setHoveredFeature(null)}
                sx={{
                  position: 'absolute',
                  left: `${50 + feature.coordinates[0] * 20}px`,
                  top: `${50 + feature.coordinates[1] * 20}px`,
                  transform: 'translate(-50%, -50%)',
                  cursor: 'pointer',
                  zIndex: 2,
                  transition: 'all 0.2s ease-in-out',
                  '&:hover': {
                    transform: 'translate(-50%, -50%) scale(1.2)',
                    zIndex: 3,
                  },
                }}
              >
                <Tooltip
                  title={
                    <Box>
                      <Typography variant="subtitle2" sx={{ fontWeight: 600 }}>
                        {feature.name}
                      </Typography>
                      <Typography variant="caption">
                        Type: {feature.type}
                      </Typography>
                      <br />
                      <Typography variant="caption">
                        Profondeur: {feature.depth}m
                      </Typography>
                      <br />
                      <Typography variant="caption">
                        Confiance: {Math.round(feature.confidence * 100)}%
                      </Typography>
                    </Box>
                  }
                  arrow
                >
                  <Box
                    sx={{
                      width: 24,
                      height: 24,
                      borderRadius: '50%',
                      backgroundColor: getFeatureColor(feature.type),
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      color: 'white',
                      fontSize: '12px',
                      boxShadow: '0 2px 4px rgba(0,0,0,0.2)',
                      border: selectedFeature?.id === feature.id ? '2px solid #fff' : 'none',
                    }}
                  >
                    {getFeatureIcon(feature.type)}
                  </Box>
                </Tooltip>
              </Box>
            ))}

            {/* Légende */}
            <Box
              sx={{
                position: 'absolute',
                bottom: 10,
                left: 10,
                backgroundColor: 'rgba(255,255,255,0.9)',
                padding: 1,
                borderRadius: 1,
                display: 'flex',
                gap: 1,
                flexWrap: 'wrap',
              }}
            >
              {Object.entries(visibleLayers).map(([layer, visible]) => (
                <Chip
                  key={layer}
                  icon={getFeatureIcon(layer)}
                  label={layer}
                  size="small"
                  color={visible ? 'primary' : 'default'}
                  onClick={() => toggleLayer(layer)}
                  sx={{ textTransform: 'capitalize' }}
                />
              ))}
            </Box>
          </Box>
        </Grid>

        <Grid item xs={12} md={4}>
          <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
            {/* Contrôles de zoom et rotation */}
            <Card>
              <CardContent>
                <Typography variant="subtitle2" gutterBottom>
                  Contrôles de vue
                </Typography>
                
                <Box sx={{ mb: 2 }}>
                  <Typography variant="caption" color="text.secondary">
                    Zoom: {Math.round(zoom * 100)}%
                  </Typography>
                  <Slider
                    value={zoom}
                    onChange={handleZoomChange}
                    min={0.1}
                    max={3}
                    step={0.1}
                    size="small"
                  />
                </Box>

                <Box>
                  <Typography variant="caption" color="text.secondary">
                    Rotation: {rotation}°
                  </Typography>
                  <Slider
                    value={rotation}
                    onChange={handleRotationChange}
                    min={-180}
                    max={180}
                    step={15}
                    size="small"
                  />
                </Box>
              </CardContent>
            </Card>

            {/* Informations sur la feature sélectionnée */}
            {selectedFeature && (
              <Card>
                <CardContent>
                  <Typography variant="subtitle2" gutterBottom>
                    Feature sélectionnée
                  </Typography>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
                    <Box
                      sx={{
                        width: 16,
                        height: 16,
                        borderRadius: '50%',
                        backgroundColor: getFeatureColor(selectedFeature.type),
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        color: 'white',
                        fontSize: '10px',
                      }}
                    >
                      {getFeatureIcon(selectedFeature.type)}
                    </Box>
                    <Typography variant="body2" sx={{ fontWeight: 600 }}>
                      {selectedFeature.name}
                    </Typography>
                  </Box>
                  <Typography variant="caption" color="text.secondary">
                    Type: {selectedFeature.type}
                  </Typography>
                  <br />
                  <Typography variant="caption" color="text.secondary">
                    Profondeur: {selectedFeature.depth}m
                  </Typography>
                  <br />
                  <Typography variant="caption" color="text.secondary">
                    Confiance: {Math.round(selectedFeature.confidence * 100)}%
                  </Typography>
                </CardContent>
              </Card>
            )}

            {/* Statistiques */}
            <Card>
              <CardContent>
                <Typography variant="subtitle2" gutterBottom>
                  Statistiques
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Total features: {data.length}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Features visibles: {filteredData.length}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Types: {Object.keys(visibleLayers).filter(layer => visibleLayers[layer as keyof typeof visibleLayers]).length}
                </Typography>
              </CardContent>
            </Card>
          </Box>
        </Grid>
      </Grid>
    </Paper>
  );
};

export default GeologicalMap;
