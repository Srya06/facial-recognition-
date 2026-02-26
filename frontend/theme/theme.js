import { createTheme } from '@mui/material/styles';

// Primary Blue #1D18DC
// Dark Accent #222151
// Light Gray #F8F8F9

const theme = createTheme({
  palette: {
    primary: {
      main: '#1D18DC',
      light: '#4A45E3',
      dark: '#14109A',
      contrastText: '#FFFFFF',
    },
    secondary: {
      main: '#222151',
      light: '#3E3D7A',
      dark: '#15143B',
      contrastText: '#FFFFFF',
    },
    success: {
      main: '#4CAF50',
      light: '#81C784',
      dark: '#388E3C',
    },
    error: {
      main: '#F44336',
      light: '#E57373',
      dark: '#D32F2F',
    },
    warning: {
      main: '#FFC107',
      light: '#FFD54F',
      dark: '#FFA000',
    },
    background: {
      default: '#F8F8F9',
      paper: '#FFFFFF',
    },
    text: {
      primary: '#222151',
      secondary: '#666666',
    },
  },
  typography: {
    fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
    h1: {
      fontSize: '2.5rem',
      fontWeight: 600,
      color: '#222151',
    },
    h2: {
      fontSize: '2rem',
      fontWeight: 600,
      color: '#222151',
    },
    h3: {
      fontSize: '1.75rem',
      fontWeight: 600,
      color: '#222151',
    },
    h4: {
      fontSize: '1.5rem',
      fontWeight: 500,
      color: '#222151',
    },
    h5: {
      fontSize: '1.25rem',
      fontWeight: 500,
      color: '#222151',
    },
    h6: {
      fontSize: '1rem',
      fontWeight: 500,
      color: '#222151',
    },
    body1: {
      fontSize: '1rem',
      color: '#666666',
    },
    body2: {
      fontSize: '0.875rem',
      color: '#666666',
    },
  },
  components: {
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: 8,
          textTransform: 'none',
          fontWeight: 500,
          padding: '10px 24px',
        },
        contained: {
          boxShadow: 'none',
          '&:hover': {
            boxShadow: '0px 4px 12px rgba(29, 24, 220, 0.2)',
          },
        },
      },
    },
    MuiCard: {
      styleOverrides: {
        root: {
          borderRadius: 12,
          boxShadow: '0px 4px 20px rgba(0, 0, 0, 0.05)',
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
  },
});

export default theme;