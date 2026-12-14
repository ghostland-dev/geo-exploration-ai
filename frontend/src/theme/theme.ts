import { createTheme, ThemeOptions } from '@mui/material/styles';

// Palette de couleurs géologiques
const geologicalColors = {
  primary: {
    50: '#e8f4fd',
    100: '#c5e2f9',
    200: '#9fcef5',
    300: '#79baf1',
    400: '#5cabee',
    500: '#3f9ceb', // Bleu géologique principal
    600: '#398dd4',
    700: '#317bbd',
    800: '#2969a6',
    900: '#1e4a7f',
  },
  secondary: {
    50: '#f0f9e8',
    100: '#d9f0c1',
    200: '#c0e696',
    300: '#a7dc6b',
    400: '#94d54b',
    500: '#81ce2b', // Vert minéral
    600: '#73b926',
    700: '#63a21f',
    800: '#538b18',
    900: '#3a660f',
  },
  mineral: {
    gold: '#FFD700',
    silver: '#C0C0C0',
    copper: '#B87333',
    iron: '#8B4513',
    coal: '#36454F',
    diamond: '#B9F2FF',
    platinum: '#E5E4E2',
    uranium: '#00FF00',
  },
  geological: {
    sedimentary: '#8B4513',
    igneous: '#FF6B35',
    metamorphic: '#6A0572',
    fault: '#FF0000',
    fold: '#0000FF',
    unconformity: '#FFA500',
  },
  status: {
    high: '#4CAF50',
    medium: '#FF9800',
    low: '#F44336',
    unknown: '#9E9E9E',
  }
};

// Configuration du thème
const themeOptions: ThemeOptions = {
  palette: {
    mode: 'light',
    primary: {
      main: geologicalColors.primary[500],
      light: geologicalColors.primary[300],
      dark: geologicalColors.primary[700],
      contrastText: '#ffffff',
    },
    secondary: {
      main: geologicalColors.secondary[500],
      light: geologicalColors.secondary[300],
      dark: geologicalColors.secondary[700],
      contrastText: '#ffffff',
    },
    background: {
      default: '#f8f9fa',
      paper: '#ffffff',
    },
    text: {
      primary: '#2c3e50',
      secondary: '#7f8c8d',
    },
    error: {
      main: '#e74c3c',
      light: '#ffcdd2',
      dark: '#c62828',
    },
    warning: {
      main: '#f39c12',
      light: '#ffe0b2',
      dark: '#ef6c00',
    },
    info: {
      main: '#3498db',
      light: '#bbdefb',
      dark: '#1976d2',
    },
    success: {
      main: '#2ecc71',
      light: '#c8e6c9',
      dark: '#388e3c',
    },
  },
  typography: {
    fontFamily: '"Inter", "Roboto", "Helvetica", "Arial", sans-serif',
    h1: {
      fontSize: '2.5rem',
      fontWeight: 700,
      lineHeight: 1.2,
      letterSpacing: '-0.02em',
    },
    h2: {
      fontSize: '2rem',
      fontWeight: 600,
      lineHeight: 1.3,
      letterSpacing: '-0.01em',
    },
    h3: {
      fontSize: '1.75rem',
      fontWeight: 600,
      lineHeight: 1.4,
    },
    h4: {
      fontSize: '1.5rem',
      fontWeight: 600,
      lineHeight: 1.4,
    },
    h5: {
      fontSize: '1.25rem',
      fontWeight: 600,
      lineHeight: 1.5,
    },
    h6: {
      fontSize: '1.125rem',
      fontWeight: 600,
      lineHeight: 1.5,
    },
    body1: {
      fontSize: '1rem',
      lineHeight: 1.6,
    },
    body2: {
      fontSize: '0.875rem',
      lineHeight: 1.6,
    },
    button: {
      fontSize: '0.875rem',
      fontWeight: 600,
      textTransform: 'none',
    },
  },
  shape: {
    borderRadius: 12,
  },
  spacing: 8,
  components: {
    MuiCssBaseline: {
      styleOverrides: {
        body: {
          scrollbarColor: '#bdbdbd #f1f1f1',
          '&::-webkit-scrollbar, & *::-webkit-scrollbar': {
            width: 8,
            height: 8,
          },
          '&::-webkit-scrollbar-thumb, & *::-webkit-scrollbar-thumb': {
            borderRadius: 4,
            backgroundColor: '#bdbdbd',
          },
          '&::-webkit-scrollbar-thumb:hover, & *::-webkit-scrollbar-thumb:hover': {
            backgroundColor: '#9e9e9e',
          },
        },
      },
    },
    MuiCard: {
      styleOverrides: {
        root: {
          borderRadius: 16,
          boxShadow: '0 2px 8px rgba(0, 0, 0, 0.1)',
          transition: 'all 0.2s ease-in-out',
          '&:hover': {
            boxShadow: '0 4px 16px rgba(0, 0, 0, 0.15)',
            transform: 'translateY(-2px)',
          },
        },
      },
    },
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: 8,
          textTransform: 'none',
          fontWeight: 600,
          padding: '8px 16px',
          transition: 'all 0.2s ease-in-out',
        },
        contained: {
          boxShadow: '0 2px 4px rgba(0, 0, 0, 0.1)',
          '&:hover': {
            boxShadow: '0 4px 8px rgba(0, 0, 0, 0.15)',
            transform: 'translateY(-1px)',
          },
        },
      },
    },
    MuiChip: {
      styleOverrides: {
        root: {
          borderRadius: 8,
          fontWeight: 500,
        },
      },
    },
    MuiTextField: {
      styleOverrides: {
        root: {
          '& .MuiOutlinedInput-root': {
            borderRadius: 8,
          },
        },
      },
    },
    MuiAppBar: {
      styleOverrides: {
        root: {
          boxShadow: '0 2px 8px rgba(0, 0, 0, 0.1)',
          background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        },
      },
    },
    MuiDrawer: {
      styleOverrides: {
        paper: {
          borderRight: '1px solid #e0e0e0',
        },
      },
    },
    MuiTabs: {
      styleOverrides: {
        root: {
          borderBottom: '1px solid #e0e0e0',
        },
        indicator: {
          height: 3,
          borderRadius: '3px 3px 0 0',
        },
      },
    },
    MuiTab: {
      styleOverrides: {
        root: {
          textTransform: 'none',
          fontWeight: 600,
          minHeight: 48,
        },
      },
    },
    MuiTableHead: {
      styleOverrides: {
        root: {
          backgroundColor: '#f8f9fa',
        },
      },
    },
    MuiTableCell: {
      styleOverrides: {
        head: {
          fontWeight: 600,
          color: '#2c3e50',
        },
      },
    },
  },
};

// Créer le thème
const theme = createTheme(themeOptions);

// Ajouter les couleurs personnalisées au thème
declare module '@mui/material/styles' {
  interface Theme {
    geological: typeof geologicalColors;
  }
  interface ThemeOptions {
    geological?: typeof geologicalColors;
  }
}

// Étendre le thème avec les couleurs géologiques
const extendedTheme = createTheme({
  ...theme,
  geological: geologicalColors,
});

export default extendedTheme;
