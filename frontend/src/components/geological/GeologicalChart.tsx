import React, { useMemo } from 'react';
import {
  Box,
  Typography,
  Paper,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Chip,
  Tooltip,
  IconButton,
} from '@mui/material';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip as RechartsTooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  LineChart,
  Line,
  ScatterChart,
  Scatter,
  Area,
  AreaChart,
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  Radar,
} from 'recharts';
import {
  Download,
  Fullscreen,
  Refresh,
  FilterList,
} from '@mui/icons-material';

export type ChartType = 'bar' | 'line' | 'pie' | 'scatter' | 'area' | 'radar';

interface GeologicalChartProps {
  title: string;
  data: any[];
  type: ChartType;
  xKey: string;
  yKey?: string;
  colorKey?: string;
  height?: number;
  showControls?: boolean;
  onExport?: () => void;
  onRefresh?: () => void;
  onFullscreen?: () => void;
  customColors?: string[];
  description?: string;
  units?: {
    x?: string;
    y?: string;
  };
}

const GeologicalChart: React.FC<GeologicalChartProps> = ({
  title,
  data,
  type,
  xKey,
  yKey,
  colorKey,
  height = 300,
  showControls = true,
  onExport,
  onRefresh,
  onFullscreen,
  customColors,
  description,
  units = {},
}) => {
  const defaultColors = [
    '#3f9ceb', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6',
    '#1abc9c', '#34495e', '#e67e22', '#3498db', '#2c3e50'
  ];

  const colors = customColors || defaultColors;

  const chartConfig = useMemo(() => {
    const config: any = {
      bar: {
        chart: BarChart,
        component: Bar,
        props: {
          dataKey: yKey,
          fill: colors[0],
          radius: [4, 4, 0, 0],
        },
      },
      line: {
        chart: LineChart,
        component: Line,
        props: {
          type: 'monotone',
          dataKey: yKey,
          stroke: colors[0],
          strokeWidth: 3,
          dot: { r: 4 },
          activeDot: { r: 6 },
        },
      },
      pie: {
        chart: PieChart,
        component: Pie,
        props: {
          dataKey: yKey || 'value',
          cx: '50%',
          cy: '50%',
          outerRadius: 80,
          label: true,
        },
      },
      scatter: {
        chart: ScatterChart,
        component: Scatter,
        props: {
          dataKey: yKey,
          fill: colors[0],
        },
      },
      area: {
        chart: AreaChart,
        component: Area,
        props: {
          type: 'monotone',
          dataKey: yKey,
          stroke: colors[0],
          fill: colors[0],
          fillOpacity: 0.3,
        },
      },
      radar: {
        chart: RadarChart,
        component: Radar,
        props: {
          dataKey: yKey,
          stroke: colors[0],
          fill: colors[0],
          fillOpacity: 0.3,
        },
      },
    };

    return config[type];
  }, [type, yKey, colors]);

  const renderChart = () => {
    const ChartComponent = chartConfig.chart;
    const Component = chartConfig.component;
    const props = chartConfig.props;

    const commonProps = {
      width: '100%',
      height: height,
      data: data,
      margin: { top: 20, right: 30, left: 20, bottom: 5 },
    };

    switch (type) {
      case 'bar':
        return (
          <ChartComponent {...commonProps}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis 
              dataKey={xKey} 
              tick={{ fontSize: 12 }}
              label={{ value: units.x, position: 'insideBottom', offset: -5 }}
            />
            <YAxis 
              tick={{ fontSize: 12 }}
              label={{ value: units.y, angle: -90, position: 'insideLeft' }}
            />
            <RechartsTooltip 
              contentStyle={{ 
                backgroundColor: '#fff', 
                border: '1px solid #ccc',
                borderRadius: 8,
                boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
              }}
            />
            <Component {...props} />
          </ChartComponent>
        );

      case 'line':
        return (
          <ChartComponent {...commonProps}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis 
              dataKey={xKey} 
              tick={{ fontSize: 12 }}
              label={{ value: units.x, position: 'insideBottom', offset: -5 }}
            />
            <YAxis 
              tick={{ fontSize: 12 }}
              label={{ value: units.y, angle: -90, position: 'insideLeft' }}
            />
            <RechartsTooltip 
              contentStyle={{ 
                backgroundColor: '#fff', 
                border: '1px solid #ccc',
                borderRadius: 8,
                boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
              }}
            />
            <Component {...props} />
          </ChartComponent>
        );

      case 'pie':
        return (
          <ChartComponent {...commonProps}>
            <RechartsTooltip 
              contentStyle={{ 
                backgroundColor: '#fff', 
                border: '1px solid #ccc',
                borderRadius: 8,
                boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
              }}
            />
            <Component {...props}>
              {data.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={colors[index % colors.length]} />
              ))}
            </Component>
          </ChartComponent>
        );

      case 'scatter':
        return (
          <ChartComponent {...commonProps}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis 
              dataKey={xKey} 
              tick={{ fontSize: 12 }}
              label={{ value: units.x, position: 'insideBottom', offset: -5 }}
            />
            <YAxis 
              tick={{ fontSize: 12 }}
              label={{ value: units.y, angle: -90, position: 'insideLeft' }}
            />
            <RechartsTooltip 
              contentStyle={{ 
                backgroundColor: '#fff', 
                border: '1px solid #ccc',
                borderRadius: 8,
                boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
              }}
            />
            <Component {...props} />
          </ChartComponent>
        );

      case 'area':
        return (
          <ChartComponent {...commonProps}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis 
              dataKey={xKey} 
              tick={{ fontSize: 12 }}
              label={{ value: units.x, position: 'insideBottom', offset: -5 }}
            />
            <YAxis 
              tick={{ fontSize: 12 }}
              label={{ value: units.y, angle: -90, position: 'insideLeft' }}
            />
            <RechartsTooltip 
              contentStyle={{ 
                backgroundColor: '#fff', 
                border: '1px solid #ccc',
                borderRadius: 8,
                boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
              }}
            />
            <Component {...props} />
          </ChartComponent>
        );

      case 'radar':
        return (
          <ChartComponent {...commonProps}>
            <PolarGrid />
            <PolarAngleAxis dataKey={xKey} />
            <PolarRadiusAxis tick={{ fontSize: 12 }} />
            <RechartsTooltip 
              contentStyle={{ 
                backgroundColor: '#fff', 
                border: '1px solid #ccc',
                borderRadius: 8,
                boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
              }}
            />
            <Component {...props} />
          </ChartComponent>
        );

      default:
        return <div>Type de graphique non supporté</div>;
    }
  };

  return (
    <Paper sx={{ p: 3, height: '100%' }}>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
        <Box>
          <Typography variant="h6" component="h3" sx={{ fontWeight: 600 }}>
            {title}
          </Typography>
          {description && (
            <Typography variant="body2" color="text.secondary">
              {description}
            </Typography>
          )}
        </Box>
        
        {showControls && (
          <Box sx={{ display: 'flex', gap: 1 }}>
            {onRefresh && (
              <Tooltip title="Actualiser">
                <IconButton size="small" onClick={onRefresh}>
                  <Refresh />
                </IconButton>
              </Tooltip>
            )}
            {onExport && (
              <Tooltip title="Exporter">
                <IconButton size="small" onClick={onExport}>
                  <Download />
                </IconButton>
              </Tooltip>
            )}
            {onFullscreen && (
              <Tooltip title="Plein écran">
                <IconButton size="small" onClick={onFullscreen}>
                  <Fullscreen />
                </IconButton>
              </Tooltip>
            )}
          </Box>
        )}
      </Box>

      <Box sx={{ height: height + 50 }}>
        <ResponsiveContainer width="100%" height="100%">
          {renderChart()}
        </ResponsiveContainer>
      </Box>

      {data.length === 0 && (
        <Box sx={{ 
          display: 'flex', 
          alignItems: 'center', 
          justifyContent: 'center', 
          height: height,
          color: 'text.secondary'
        }}>
          <Typography variant="body2">
            Aucune donnée disponible
          </Typography>
        </Box>
      )}
    </Paper>
  );
};

export default GeologicalChart;
