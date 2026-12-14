import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { Box } from '@mui/material';
import theme from './theme/theme';

// Import des composants
import Navbar from './components/Navbar';
import HomePage from './pages/HomePage';
import MultimodalAnalysisPage from './pages/MultimodalAnalysisPage';
import Modeling3DPage from './pages/Modeling3DPage';
import DrillingOptimizationPage from './pages/DrillingOptimizationPage';
import ReportsPage from './pages/ReportsPage';

// Le thème est maintenant importé depuis theme/theme.ts

function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Router>
        <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: '100vh' }}>
          <Navbar />
          <Box component="main" sx={{ flexGrow: 1, pt: 8 }}>
            <Routes>
              <Route path="/" element={<HomePage />} />
              <Route path="/multimodal" element={<MultimodalAnalysisPage />} />
              <Route path="/modeling" element={<Modeling3DPage />} />
              <Route path="/drilling" element={<DrillingOptimizationPage />} />
              <Route path="/reports" element={<ReportsPage />} />
            </Routes>
          </Box>
        </Box>
      </Router>
    </ThemeProvider>
  );
}

export default App;