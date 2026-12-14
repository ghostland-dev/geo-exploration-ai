import React, { useState, useRef } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Grid,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  TextField,
  Checkbox,
  FormControlLabel,
  Chip,
  Alert,
  CircularProgress,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Divider,
} from '@mui/material';
import {
  PictureAsPdf,
  Description,
  Download,
  Settings,
  Assessment,
  Science,
  Build,
  Analytics,
  CheckCircle,
  Warning,
  Error,
} from '@mui/icons-material';
import jsPDF from 'jspdf';
import html2canvas from 'html2canvas';

interface GeologicalReportGeneratorProps {
  data: {
    projectName: string;
    location: string;
    date: string;
    geologist: string;
    company: string;
    analyses: any[];
    findings: any[];
    recommendations: any[];
  };
}

interface ReportTemplate {
  id: string;
  name: string;
  description: string;
  sections: string[];
  icon: React.ReactNode;
}

const GeologicalReportGenerator: React.FC<GeologicalReportGeneratorProps> = ({ data }) => {
  const [selectedTemplate, setSelectedTemplate] = useState<string>('standard');
  const [reportOptions, setReportOptions] = useState({
    includeExecutiveSummary: true,
    includeTechnicalDetails: true,
    includeCharts: true,
    includeMaps: true,
    includeRecommendations: true,
    includeAppendices: true,
    language: 'fr',
    format: 'pdf',
    quality: 'high',
  });
  const [generating, setGenerating] = useState(false);
  const [previewOpen, setPreviewOpen] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const reportRef = useRef<HTMLDivElement>(null);

  const templates: ReportTemplate[] = [
    {
      id: 'standard',
      name: 'Rapport Standard',
      description: 'Rapport géologique standard avec toutes les sections',
      sections: ['Résumé', 'Méthodologie', 'Résultats', 'Recommandations'],
      icon: <Description />,
    },
    {
      id: 'executive',
      name: 'Rapport Exécutif',
      description: 'Rapport condensé pour la direction',
      sections: ['Résumé exécutif', 'Points clés', 'Recommandations'],
      icon: <Assessment />,
    },
    {
      id: 'technical',
      name: 'Rapport Technique',
      description: 'Rapport détaillé pour les géologues',
      sections: ['Méthodologie', 'Données brutes', 'Analyses', 'Interprétations'],
      icon: <Science />,
    },
    {
      id: 'mining',
      name: 'Rapport Minier',
      description: 'Rapport spécialisé pour les opérations minières',
      sections: ['Ressources', 'Réserves', 'Planification', 'Coûts'],
      icon: <Build />,
    },
  ];

  const generateReport = async () => {
    setGenerating(true);
    setError(null);

    try {
      const timestamp = new Date().toISOString().split('T')[0];
      const filename = `rapport_geologique_${data.projectName.toLowerCase().replace(/\s+/g, '_')}_${timestamp}`;

      if (reportOptions.format === 'pdf') {
        await generatePDF(filename);
      } else {
        await generateHTML(filename);
      }

      setPreviewOpen(true);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erreur lors de la génération du rapport');
    } finally {
      setGenerating(false);
    }
  };

  const generatePDF = async (filename: string) => {
    if (!reportRef.current) {
      setError('Élément de rapport non trouvé');
      return;
    }

    const canvas = await html2canvas(reportRef.current, {
      scale: reportOptions.quality === 'high' ? 2 : reportOptions.quality === 'medium' ? 1.5 : 1,
      useCORS: true,
      allowTaint: true,
    });

    const imgData = canvas.toDataURL('image/png');
    const pdf = new jsPDF('p', 'mm', 'a4');

    const imgWidth = 210;
    const imgHeight = (canvas.height * imgWidth) / canvas.width;

    // Page de couverture
    pdf.setFontSize(20);
    pdf.text('RAPPORT GÉOLOGIQUE', 20, 30);
    pdf.setFontSize(16);
    pdf.text(data.projectName, 20, 45);
    pdf.setFontSize(12);
    pdf.text(`Localisation: ${data.location}`, 20, 60);
    pdf.text(`Date: ${data.date}`, 20, 70);
    pdf.text(`Géologue: ${data.geologist}`, 20, 80);
    pdf.text(`Entreprise: ${data.company}`, 20, 90);

    pdf.addPage();
    pdf.addImage(imgData, 'PNG', 0, 0, imgWidth, imgHeight);

    pdf.save(`${filename}.pdf`);
  };

  const generateHTML = async (filename: string) => {
    if (!reportRef.current) {
      setError('Élément de rapport non trouvé');
      return;
    }

    const htmlContent = reportRef.current.innerHTML;
    const fullHTML = `
      <!DOCTYPE html>
      <html lang="fr">
      <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Rapport Géologique - ${data.projectName}</title>
        <style>
          body { font-family: Arial, sans-serif; margin: 20px; }
          .header { text-align: center; margin-bottom: 30px; }
          .section { margin-bottom: 25px; }
          .chart { max-width: 100%; height: auto; }
          table { width: 100%; border-collapse: collapse; margin: 10px 0; }
          th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
          th { background-color: #f2f2f2; }
        </style>
      </head>
      <body>
        ${htmlContent}
      </body>
      </html>
    `;

    const blob = new Blob([fullHTML], { type: 'text/html' });
    const link = document.createElement('a');
    link.download = `${filename}.html`;
    link.href = URL.createObjectURL(blob);
    link.click();
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'high': return <CheckCircle color="success" />;
      case 'medium': return <Warning color="warning" />;
      case 'low': return <Error color="error" />;
      default: return <Analytics />;
    }
  };

  return (
    <Box>
      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
            <Settings />
            Générateur de Rapports Géologiques
          </Typography>

          <Grid container spacing={3}>
            <Grid item xs={12} md={6}>
              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Modèle de rapport</InputLabel>
                <Select
                  value={selectedTemplate}
                  onChange={(e) => setSelectedTemplate(e.target.value)}
                >
                  {templates.map((template) => (
                    <MenuItem key={template.id} value={template.id}>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                        {template.icon}
                        <Box>
                          <Typography variant="body1">{template.name}</Typography>
                          <Typography variant="caption" color="text.secondary">
                            {template.description}
                          </Typography>
                        </Box>
                      </Box>
                    </MenuItem>
                  ))}
                </Select>
              </FormControl>

              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Format de sortie</InputLabel>
                <Select
                  value={reportOptions.format}
                  onChange={(e) => setReportOptions(prev => ({ ...prev, format: e.target.value }))}
                >
                  <MenuItem value="pdf">PDF</MenuItem>
                  <MenuItem value="html">HTML</MenuItem>
                </Select>
              </FormControl>

              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Qualité</InputLabel>
                <Select
                  value={reportOptions.quality}
                  onChange={(e) => setReportOptions(prev => ({ ...prev, quality: e.target.value }))}
                >
                  <MenuItem value="low">Basse</MenuItem>
                  <MenuItem value="medium">Moyenne</MenuItem>
                  <MenuItem value="high">Haute</MenuItem>
                </Select>
              </FormControl>
            </Grid>

            <Grid item xs={12} md={6}>
              <Typography variant="subtitle2" gutterBottom>
                Sections à inclure
              </Typography>
              <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                <FormControlLabel
                  control={
                    <Checkbox
                      checked={reportOptions.includeExecutiveSummary}
                      onChange={(e) => setReportOptions(prev => ({ ...prev, includeExecutiveSummary: e.target.checked }))}
                    />
                  }
                  label="Résumé exécutif"
                />
                <FormControlLabel
                  control={
                    <Checkbox
                      checked={reportOptions.includeTechnicalDetails}
                      onChange={(e) => setReportOptions(prev => ({ ...prev, includeTechnicalDetails: e.target.checked }))}
                    />
                  }
                  label="Détails techniques"
                />
                <FormControlLabel
                  control={
                    <Checkbox
                      checked={reportOptions.includeCharts}
                      onChange={(e) => setReportOptions(prev => ({ ...prev, includeCharts: e.target.checked }))}
                    />
                  }
                  label="Graphiques et visualisations"
                />
                <FormControlLabel
                  control={
                    <Checkbox
                      checked={reportOptions.includeMaps}
                      onChange={(e) => setReportOptions(prev => ({ ...prev, includeMaps: e.target.checked }))}
                    />
                  }
                  label="Cartes géologiques"
                />
                <FormControlLabel
                  control={
                    <Checkbox
                      checked={reportOptions.includeRecommendations}
                      onChange={(e) => setReportOptions(prev => ({ ...prev, includeRecommendations: e.target.checked }))}
                    />
                  }
                  label="Recommandations"
                />
              </Box>
            </Grid>
          </Grid>

          {error && (
            <Alert severity="error" sx={{ mt: 2 }}>
              {error}
            </Alert>
          )}

          <Box sx={{ display: 'flex', gap: 2, mt: 3 }}>
            <Button
              variant="contained"
              startIcon={generating ? <CircularProgress size={20} /> : <PictureAsPdf />}
              onClick={generateReport}
              disabled={generating}
            >
              {generating ? 'Génération...' : 'Générer le rapport'}
            </Button>
            <Button
              variant="outlined"
              startIcon={<Description />}
              onClick={() => setPreviewOpen(true)}
            >
              Aperçu
            </Button>
          </Box>
        </CardContent>
      </Card>

      {/* Aperçu du rapport */}
      <Dialog open={previewOpen} onClose={() => setPreviewOpen(false)} maxWidth="lg" fullWidth>
        <DialogTitle>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <Typography variant="h6">Aperçu du Rapport</Typography>
            <Button
              variant="outlined"
              startIcon={<Download />}
              onClick={generateReport}
              disabled={generating}
            >
              Télécharger
            </Button>
          </Box>
        </DialogTitle>
        <DialogContent>
          <Box ref={reportRef} sx={{ p: 2, backgroundColor: '#fff' }}>
            {/* En-tête du rapport */}
            <Box sx={{ textAlign: 'center', mb: 4, borderBottom: '2px solid #ccc', pb: 2 }}>
              <Typography variant="h4" component="h1" sx={{ fontWeight: 700, mb: 1 }}>
                RAPPORT GÉOLOGIQUE
              </Typography>
              <Typography variant="h5" component="h2" sx={{ mb: 2 }}>
                {data.projectName}
              </Typography>
              <Typography variant="body1" color="text.secondary">
                {data.location} • {data.date}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Géologue: {data.geologist} • Entreprise: {data.company}
              </Typography>
            </Box>

            {/* Résumé exécutif */}
            {reportOptions.includeExecutiveSummary && (
              <Box sx={{ mb: 4 }}>
                <Typography variant="h5" component="h3" sx={{ fontWeight: 600, mb: 2 }}>
                  Résumé Exécutif
                </Typography>
                <Typography variant="body1" paragraph>
                  Ce rapport présente les résultats de l'analyse géologique effectuée sur le site de {data.location}.
                  Les analyses multimodales ont révélé plusieurs zones d'intérêt pour l'exploration minière et pétrolière.
                </Typography>
                <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                  <Chip label={`${data.analyses.length} analyses effectuées`} color="primary" />
                  <Chip label={`${data.findings.length} découvertes`} color="success" />
                  <Chip label={`${data.recommendations.length} recommandations`} color="info" />
                </Box>
              </Box>
            )}

            {/* Détails techniques */}
            {reportOptions.includeTechnicalDetails && (
              <Box sx={{ mb: 4 }}>
                <Typography variant="h5" component="h3" sx={{ fontWeight: 600, mb: 2 }}>
                  Détails Techniques
                </Typography>
                <Grid container spacing={2}>
                  <Grid item xs={12} md={6}>
                    <Typography variant="h6" gutterBottom>
                      Analyses Effectuées
                    </Typography>
                    <List dense>
                      {data.analyses.map((analysis, index) => (
                        <ListItem key={index}>
                          <ListItemIcon>{getStatusIcon(analysis.status)}</ListItemIcon>
                          <ListItemText
                            primary={analysis.type}
                            secondary={`Confiance: ${Math.round(analysis.confidence * 100)}%`}
                          />
                        </ListItem>
                      ))}
                    </List>
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <Typography variant="h6" gutterBottom>
                      Découvertes Principales
                    </Typography>
                    <List dense>
                      {data.findings.map((finding, index) => (
                        <ListItem key={index}>
                          <ListItemIcon>{getStatusIcon(finding.severity)}</ListItemIcon>
                          <ListItemText
                            primary={finding.name}
                            secondary={finding.description}
                          />
                        </ListItem>
                      ))}
                    </List>
                  </Grid>
                </Grid>
              </Box>
            )}

            {/* Recommandations */}
            {reportOptions.includeRecommendations && (
              <Box sx={{ mb: 4 }}>
                <Typography variant="h5" component="h3" sx={{ fontWeight: 600, mb: 2 }}>
                  Recommandations
                </Typography>
                <List>
                  {data.recommendations.map((rec, index) => (
                    <ListItem key={index} sx={{ alignItems: 'flex-start' }}>
                      <ListItemIcon sx={{ mt: 1 }}>
                        {getStatusIcon(rec.priority)}
                      </ListItemIcon>
                      <ListItemText
                        primary={
                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
                            <Typography variant="subtitle1" sx={{ fontWeight: 600 }}>
                              {rec.title}
                            </Typography>
                            <Chip
                              label={rec.priority.toUpperCase()}
                              size="small"
                              color={rec.priority === 'high' ? 'error' : rec.priority === 'medium' ? 'warning' : 'success'}
                            />
                          </Box>
                        }
                        secondary={
                          <Box>
                            <Typography variant="body2" paragraph>
                              {rec.description}
                            </Typography>
                            {rec.location && (
                              <Typography variant="caption" color="text.secondary">
                                Localisation: {rec.location}
                              </Typography>
                            )}
                          </Box>
                        }
                      />
                    </ListItem>
                  ))}
                </List>
              </Box>
            )}

            {/* Pied de page */}
            <Divider sx={{ my: 3 }} />
            <Box sx={{ textAlign: 'center', color: 'text.secondary' }}>
              <Typography variant="body2">
                Rapport généré le {new Date().toLocaleDateString('fr-FR')} par le système Geo-LLM
              </Typography>
            </Box>
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setPreviewOpen(false)}>
            Fermer
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default GeologicalReportGenerator;
