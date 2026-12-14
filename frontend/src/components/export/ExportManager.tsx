import React, { useRef, useState } from 'react';
import {
  Box,
  Button,
  Menu,
  MenuItem,
  ListItemIcon,
  ListItemText,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Typography,
  FormControl,
  InputLabel,
  Select,
  TextField,
  Checkbox,
  FormControlLabel,
  CircularProgress,
  Alert,
} from '@mui/material';
import {
  Download,
  PictureAsPdf,
  Image,
  TableChart,
  Description,
  Settings,
} from '@mui/icons-material';
import jsPDF from 'jspdf';
import html2canvas from 'html2canvas';
import { useReactToPrint } from 'react-to-print';

interface ExportManagerProps {
  targetRef: React.RefObject<HTMLElement>;
  title: string;
  filename?: string;
  includeCharts?: boolean;
  includeTables?: boolean;
  includeMetadata?: boolean;
}

type ExportFormat = 'pdf' | 'png' | 'svg' | 'csv' | 'excel';

interface ExportOptions {
  format: ExportFormat;
  quality: 'low' | 'medium' | 'high';
  includeTitle: boolean;
  includeDate: boolean;
  includeMetadata: boolean;
  pageSize: 'A4' | 'A3' | 'Letter';
  orientation: 'portrait' | 'landscape';
}

const ExportManager: React.FC<ExportManagerProps> = ({
  targetRef,
  title,
  filename,
  includeCharts = true,
  includeTables = true,
  includeMetadata = true,
}) => {
  const [anchorEl, setAnchorEl] = useState<null | HTMLElement>(null);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [exporting, setExporting] = useState(false);
  const [exportOptions, setExportOptions] = useState<ExportOptions>({
    format: 'pdf',
    quality: 'high',
    includeTitle: true,
    includeDate: true,
    includeMetadata: true,
    pageSize: 'A4',
    orientation: 'portrait',
  });
  const [error, setError] = useState<string | null>(null);

  const printRef = useRef<HTMLDivElement>(null);

  const handleMenuOpen = (event: React.MouseEvent<HTMLElement>) => {
    setAnchorEl(event.currentTarget);
  };

  const handleMenuClose = () => {
    setAnchorEl(null);
  };

  const handleExportClick = (format: ExportFormat) => {
    setExportOptions(prev => ({ ...prev, format }));
    setDialogOpen(true);
    handleMenuClose();
  };

  const handleExport = async () => {
    if (!targetRef.current) {
      setError('Élément cible non trouvé');
      return;
    }

    setExporting(true);
    setError(null);

    try {
      const timestamp = new Date().toISOString().split('T')[0];
      const baseFilename = filename || title.toLowerCase().replace(/\s+/g, '_');
      const finalFilename = `${baseFilename}_${timestamp}`;

      switch (exportOptions.format) {
        case 'pdf':
          await exportToPDF(finalFilename);
          break;
        case 'png':
          await exportToPNG(finalFilename);
          break;
        case 'svg':
          await exportToSVG(finalFilename);
          break;
        case 'csv':
          await exportToCSV(finalFilename);
          break;
        case 'excel':
          await exportToExcel(finalFilename);
          break;
        default:
          throw new Error('Format non supporté');
      }

      setDialogOpen(false);
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : 'Erreur lors de l\'export');
    } finally {
      setExporting(false);
    }
  };

  const exportToPDF = async (filename: string) => {
    const element = targetRef.current!;
    const canvas = await html2canvas(element, {
      scale: exportOptions.quality === 'high' ? 2 : exportOptions.quality === 'medium' ? 1.5 : 1,
      useCORS: true,
      allowTaint: true,
    });

    const imgData = canvas.toDataURL('image/png');
    const pdf = new jsPDF({
      orientation: exportOptions.orientation,
      unit: 'mm',
      format: exportOptions.pageSize.toLowerCase(),
    });

    const imgWidth = pdf.internal.pageSize.getWidth();
    const imgHeight = (canvas.height * imgWidth) / canvas.width;

    if (exportOptions.includeTitle) {
      pdf.setFontSize(16);
      pdf.text(title, 20, 20);
      pdf.setFontSize(10);
      pdf.text(`Généré le ${new Date().toLocaleDateString('fr-FR')}`, 20, 30);
      pdf.addPage();
    }

    pdf.addImage(imgData, 'PNG', 0, 0, imgWidth, imgHeight);

    if (exportOptions.includeMetadata) {
      const pageCount = pdf.getNumberOfPages();
      for (let i = 1; i <= pageCount; i++) {
        pdf.setPage(i);
        pdf.setFontSize(8);
        pdf.text(`Page ${i} sur ${pageCount}`, imgWidth - 30, imgHeight - 10);
      }
    }

    pdf.save(`${filename}.pdf`);
  };

  const exportToPNG = async (filename: string) => {
    const element = targetRef.current!;
    const canvas = await html2canvas(element, {
      scale: exportOptions.quality === 'high' ? 2 : exportOptions.quality === 'medium' ? 1.5 : 1,
      useCORS: true,
      allowTaint: true,
    });

    const link = document.createElement('a');
    link.download = `${filename}.png`;
    link.href = canvas.toDataURL('image/png');
    link.click();
  };

  const exportToSVG = async (filename: string) => {
    // Pour l'export SVG, nous utilisons une approche simplifiée
    // Dans un vrai projet, vous utiliseriez des bibliothèques comme svg-crowbar
    const element = targetRef.current!;
    const svgContent = element.innerHTML;
    
    const blob = new Blob([`
      <svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
        <foreignObject width="100%" height="100%">
          <div xmlns="http://www.w3.org/1999/xhtml">
            ${svgContent}
          </div>
        </foreignObject>
      </svg>
    `], { type: 'image/svg+xml' });

    const link = document.createElement('a');
    link.download = `${filename}.svg`;
    link.href = URL.createObjectURL(blob);
    link.click();
  };

  const exportToCSV = async (filename: string) => {
    // Extraction des données des tableaux
    const tables = targetRef.current!.querySelectorAll('table');
    let csvContent = '';

    tables.forEach((table, index) => {
      if (index > 0) csvContent += '\n\n';
      csvContent += `Tableau ${index + 1}\n`;
      
      const rows = table.querySelectorAll('tr');
      rows.forEach(row => {
        const cells = row.querySelectorAll('td, th');
        const rowData = Array.from(cells).map(cell => 
          `"${cell.textContent?.replace(/"/g, '""') || ''}"`
        );
        csvContent += rowData.join(',') + '\n';
      });
    });

    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    link.download = `${filename}.csv`;
    link.href = URL.createObjectURL(blob);
    link.click();
  };

  const exportToExcel = async (filename: string) => {
    // Pour l'export Excel, nous utilisons une approche simplifiée
    // Dans un vrai projet, vous utiliseriez des bibliothèques comme xlsx
    await exportToCSV(filename.replace('.xlsx', ''));
  };

  const handlePrint = useReactToPrint({
    contentRef: printRef,
    documentTitle: title,
  });

  return (
    <>
      <Button
        variant="outlined"
        startIcon={<Download />}
        onClick={handleMenuOpen}
        sx={{ minWidth: 120 }}
      >
        Exporter
      </Button>

      <Menu
        anchorEl={anchorEl}
        open={Boolean(anchorEl)}
        onClose={handleMenuClose}
        anchorOrigin={{ vertical: 'bottom', horizontal: 'left' }}
        transformOrigin={{ vertical: 'top', horizontal: 'left' }}
      >
        <MenuItem onClick={() => handleExportClick('pdf')}>
          <ListItemIcon><PictureAsPdf /></ListItemIcon>
          <ListItemText>PDF</ListItemText>
        </MenuItem>
        <MenuItem onClick={() => handleExportClick('png')}>
          <ListItemIcon><Image /></ListItemIcon>
          <ListItemText>PNG</ListItemText>
        </MenuItem>
        <MenuItem onClick={() => handleExportClick('svg')}>
          <ListItemIcon><Image /></ListItemIcon>
          <ListItemText>SVG</ListItemText>
        </MenuItem>
        <MenuItem onClick={() => handleExportClick('csv')}>
          <ListItemIcon><TableChart /></ListItemIcon>
          <ListItemText>CSV</ListItemText>
        </MenuItem>
        <MenuItem onClick={() => handleExportClick('excel')}>
          <ListItemIcon><TableChart /></ListItemIcon>
          <ListItemText>Excel</ListItemText>
        </MenuItem>
        <MenuItem onClick={handlePrint}>
          <ListItemIcon><Description /></ListItemIcon>
          <ListItemText>Imprimer</ListItemText>
        </MenuItem>
      </Menu>

      <Dialog open={dialogOpen} onClose={() => setDialogOpen(false)} maxWidth="sm" fullWidth>
        <DialogTitle>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
            <Settings />
            <Typography variant="h6">Options d'export</Typography>
          </Box>
        </DialogTitle>
        
        <DialogContent>
          {error && (
            <Alert severity="error" sx={{ mb: 2 }}>
              {error}
            </Alert>
          )}

          <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2, mt: 2 }}>
            <FormControl fullWidth>
              <InputLabel>Format</InputLabel>
              <Select
                value={exportOptions.format}
                onChange={(e) => setExportOptions(prev => ({ 
                  ...prev, 
                  format: e.target.value as ExportFormat 
                }))}
              >
                <MenuItem value="pdf">PDF</MenuItem>
                <MenuItem value="png">PNG</MenuItem>
                <MenuItem value="svg">SVG</MenuItem>
                <MenuItem value="csv">CSV</MenuItem>
                <MenuItem value="excel">Excel</MenuItem>
              </Select>
            </FormControl>

            <FormControl fullWidth>
              <InputLabel>Qualité</InputLabel>
              <Select
                value={exportOptions.quality}
                onChange={(e) => setExportOptions(prev => ({ 
                  ...prev, 
                  quality: e.target.value as 'low' | 'medium' | 'high' 
                }))}
              >
                <MenuItem value="low">Basse</MenuItem>
                <MenuItem value="medium">Moyenne</MenuItem>
                <MenuItem value="high">Haute</MenuItem>
              </Select>
            </FormControl>

            {exportOptions.format === 'pdf' && (
              <>
                <FormControl fullWidth>
                  <InputLabel>Taille de page</InputLabel>
                  <Select
                    value={exportOptions.pageSize}
                    onChange={(e) => setExportOptions(prev => ({ 
                      ...prev, 
                      pageSize: e.target.value as 'A4' | 'A3' | 'Letter' 
                    }))}
                  >
                    <MenuItem value="A4">A4</MenuItem>
                    <MenuItem value="A3">A3</MenuItem>
                    <MenuItem value="Letter">Letter</MenuItem>
                  </Select>
                </FormControl>

                <FormControl fullWidth>
                  <InputLabel>Orientation</InputLabel>
                  <Select
                    value={exportOptions.orientation}
                    onChange={(e) => setExportOptions(prev => ({ 
                      ...prev, 
                      orientation: e.target.value as 'portrait' | 'landscape' 
                    }))}
                  >
                    <MenuItem value="portrait">Portrait</MenuItem>
                    <MenuItem value="landscape">Paysage</MenuItem>
                  </Select>
                </FormControl>
              </>
            )}

            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
              <FormControlLabel
                control={
                  <Checkbox
                    checked={exportOptions.includeTitle}
                    onChange={(e) => setExportOptions(prev => ({ 
                      ...prev, 
                      includeTitle: e.target.checked 
                    }))}
                  />
                }
                label="Inclure le titre"
              />
              <FormControlLabel
                control={
                  <Checkbox
                    checked={exportOptions.includeDate}
                    onChange={(e) => setExportOptions(prev => ({ 
                      ...prev, 
                      includeDate: e.target.checked 
                    }))}
                  />
                }
                label="Inclure la date"
              />
              <FormControlLabel
                control={
                  <Checkbox
                    checked={exportOptions.includeMetadata}
                    onChange={(e) => setExportOptions(prev => ({ 
                      ...prev, 
                      includeMetadata: e.target.checked 
                    }))}
                  />
                }
                label="Inclure les métadonnées"
              />
            </Box>
          </Box>
        </DialogContent>

        <DialogActions>
          <Button onClick={() => setDialogOpen(false)}>
            Annuler
          </Button>
          <Button
            onClick={handleExport}
            variant="contained"
            disabled={exporting}
            startIcon={exporting ? <CircularProgress size={20} /> : <Download />}
          >
            {exporting ? 'Export en cours...' : 'Exporter'}
          </Button>
        </DialogActions>
      </Dialog>

      {/* Référence pour l'impression */}
      <div ref={printRef} style={{ display: 'none' }}>
        {targetRef.current && (
          <div dangerouslySetInnerHTML={{ __html: targetRef.current.innerHTML }} />
        )}
      </div>
    </>
  );
};

export default ExportManager;
