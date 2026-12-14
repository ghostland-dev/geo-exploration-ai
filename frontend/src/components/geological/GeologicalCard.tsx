import React from 'react';
import {
  Card,
  CardContent,
  CardHeader,
  Typography,
  Box,
  Chip,
  IconButton,
  Tooltip,
  LinearProgress,
  Divider,
} from '@mui/material';
import {
  Info,
  TrendingUp,
  Warning,
  CheckCircle,
  Error,
} from '@mui/icons-material';

interface GeologicalCardProps {
  title: string;
  subtitle?: string;
  value: string | number;
  unit?: string;
  change?: string;
  confidence?: number;
  status?: 'high' | 'medium' | 'low' | 'unknown';
  trend?: 'up' | 'down' | 'stable';
  description?: string;
  tags?: string[];
  icon?: React.ReactNode;
  onClick?: () => void;
  actions?: React.ReactNode;
  color?: 'primary' | 'secondary' | 'success' | 'warning' | 'error' | 'info';
}

const GeologicalCard: React.FC<GeologicalCardProps> = ({
  title,
  subtitle,
  value,
  unit,
  change,
  confidence,
  status,
  trend,
  description,
  tags,
  icon,
  onClick,
  actions,
  color = 'primary',
}) => {
  const getStatusColor = (status?: string) => {
    switch (status) {
      case 'high': return 'success';
      case 'medium': return 'warning';
      case 'low': return 'error';
      default: return 'default';
    }
  };

  const getStatusIcon = (status?: string) => {
    switch (status) {
      case 'high': return <CheckCircle />;
      case 'medium': return <Warning />;
      case 'low': return <Error />;
      default: return <Info />;
    }
  };

  const getTrendIcon = (trend?: string) => {
    switch (trend) {
      case 'up': return <TrendingUp sx={{ transform: 'rotate(-45deg)' }} />;
      case 'down': return <TrendingUp sx={{ transform: 'rotate(135deg)' }} />;
      default: return null;
    }
  };

  return (
    <Card
      sx={{
        height: '100%',
        cursor: onClick ? 'pointer' : 'default',
        position: 'relative',
        overflow: 'visible',
        '&:hover': onClick ? {
          transform: 'translateY(-4px)',
          boxShadow: '0 8px 25px rgba(0,0,0,0.15)',
        } : {},
      }}
      onClick={onClick}
    >
      {confidence !== undefined && (
        <Box
          sx={{
            position: 'absolute',
            top: 8,
            right: 8,
            width: 40,
            height: 40,
            borderRadius: '50%',
            backgroundColor: 'background.paper',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
          }}
        >
          <Typography variant="caption" fontWeight="bold">
            {Math.round(confidence * 100)}%
          </Typography>
        </Box>
      )}

      <CardHeader
        title={
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
            {icon}
            <Typography variant="h6" component="div" sx={{ fontWeight: 600 }}>
              {title}
            </Typography>
            {status && (
              <Chip
                icon={getStatusIcon(status)}
                label={status.toUpperCase()}
                color={getStatusColor(status) as any}
                size="small"
                sx={{ ml: 'auto' }}
              />
            )}
          </Box>
        }
        subheader={subtitle}
        action={actions}
        sx={{ pb: 1 }}
      />

      <CardContent sx={{ pt: 0 }}>
        <Box sx={{ textAlign: 'center', mb: 2 }}>
          <Typography
            variant="h3"
            component="div"
            sx={{
              fontWeight: 700,
              color: `${color}.main`,
              display: 'flex',
              alignItems: 'baseline',
              justifyContent: 'center',
              gap: 0.5,
            }}
          >
            {value}
            {unit && (
              <Typography variant="h6" component="span" color="text.secondary">
                {unit}
              </Typography>
            )}
            {trend && (
              <Tooltip title={`Tendance ${trend}`}>
                <IconButton size="small" color={trend === 'up' ? 'success' : 'error'}>
                  {getTrendIcon(trend)}
                </IconButton>
              </Tooltip>
            )}
          </Typography>
          {change && (
            <Typography variant="body2" color="text.secondary" sx={{ textAlign: 'center', mt: 0.5 }}>
              {change}
            </Typography>
          )}
        </Box>

        {description && (
          <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
            {description}
          </Typography>
        )}

        {confidence !== undefined && (
          <Box sx={{ mb: 2 }}>
            <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
              <Typography variant="caption" color="text.secondary">
                Confiance
              </Typography>
              <Typography variant="caption" color="text.secondary">
                {Math.round(confidence * 100)}%
              </Typography>
            </Box>
            <LinearProgress
              variant="determinate"
              value={confidence * 100}
              color={confidence > 0.8 ? 'success' : confidence > 0.6 ? 'warning' : 'error'}
              sx={{ height: 6, borderRadius: 3 }}
            />
          </Box>
        )}

        {tags && tags.length > 0 && (
          <>
            <Divider sx={{ my: 2 }} />
            <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
              {tags.map((tag, index) => (
                <Chip
                  key={index}
                  label={tag}
                  size="small"
                  variant="outlined"
                  color="primary"
                />
              ))}
            </Box>
          </>
        )}
      </CardContent>
    </Card>
  );
};

export default GeologicalCard;
