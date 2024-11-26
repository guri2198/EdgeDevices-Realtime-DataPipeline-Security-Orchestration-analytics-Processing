import { useState } from "react";
import { ProSidebar, Menu, MenuItem, SubMenu } from "react-pro-sidebar";
import "react-pro-sidebar/dist/css/styles.css";
import { Box, IconButton, Typography, useTheme } from "@mui/material";
import { Link } from "react-router-dom";
import { tokens } from "../../theme";
import HomeOutlinedIcon from "@mui/icons-material/HomeOutlined";
import ManageSearchIcon from "@mui/icons-material/ManageSearch";
import VideocamIcon from "@mui/icons-material/Videocam";
import CarCrashIcon from "@mui/icons-material/CarCrash";
import SettingsIcon from "@mui/icons-material/Settings";
import ReceiptOutlinedIcon from "@mui/icons-material/ReceiptOutlined";
import MenuOutlinedIcon from "@mui/icons-material/MenuOutlined";

const Item = ({ title, to, icon, selected, setSelected }) => {
  const theme = useTheme();
  const colors = tokens(theme.palette.mode);
  return (
    <MenuItem
      active={selected === title}
      style={{
        color: colors.grey[100],
      }}
      onClick={() => setSelected(title)}
      icon={icon}
    >
      <Typography>{title}</Typography>
      <Link to={to} />
    </MenuItem>
  );
};

const Sidebar = () => {
  const theme = useTheme();
  const colors = tokens(theme.palette.mode);
  const [isCollapsed, setIsCollapsed] = useState(false);
  const [selected, setSelected] = useState("Dashboard");

  return (
    <Box
      sx={{
        height: "100vh",
        "& .pro-sidebar-inner": {
          background: `${colors.primary[400]} !important`,
        },
        "& .pro-icon-wrapper": {
          backgroundColor: "transparent !important",
        },
        "& .pro-inner-item": {
          padding: "5px 35px 5px 0px !important",
        },
        "& .pro-inner-item:hover": {
          color: "#868dfb !important",
        },
        "& .pro-menu-item.active": {
          color: "#6870fa !important",
        },
      }}
    >
      <ProSidebar collapsed={isCollapsed}>
        <Menu iconShape="square">
          {/* LOGO AND MENU ICON */}
          <MenuItem
            onClick={() => setIsCollapsed(!isCollapsed)}
            icon={isCollapsed ? <MenuOutlinedIcon /> : undefined}
            style={{
              margin: "10px 0 20px 0",
              color: colors.grey[100],
            }}
          >
            {!isCollapsed && (
              <Box
                display="flex"
                justifyContent="space-between"
                alignItems="center"
                ml="15px"
              >
                <Typography variant="h3" color={colors.grey[100]}>
                  ADMIN
                </Typography>
                <IconButton onClick={() => setIsCollapsed(!isCollapsed)}>
                  <MenuOutlinedIcon />
                </IconButton>
              </Box>
            )}
          </MenuItem>

          <Box paddingLeft={isCollapsed ? undefined : "10%"}>
            <Item
              title="Home"
              to="/"
              icon={<HomeOutlinedIcon />}
              selected={selected}
              setSelected={setSelected}
            />

            <Typography
              variant="h6"
              color={colors.grey[300]}
              sx={{ m: "15px 0 5px 20px" }}
            >
              Monitoring
            </Typography>
            {/* Traffic Monitoring Dropdown */}
            <SubMenu
              title="Traffic Monitoring"
              icon={<ManageSearchIcon />}
              style={{
                color: colors.grey[100],
              }}
            >
              <MenuItem>
                <Link to="/#">Real-Time Traffic Data</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Alerts and Incidents</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Historical Data and Trends</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Sensor Metrics</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Predictive Analysis</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">User Interaction</Link>
              </MenuItem>
            </SubMenu>

            {/* IoT Node Monitoring Dropdown */}
            <SubMenu
              title="IoT Node Monitoring"
              icon={<VideocamIcon />}
              style={{
                color: colors.grey[100],
              }}
            >
              <MenuItem>
                <Link to="/#">Node Status</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Sensor Status</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Sensor Metrics</Link>
              </MenuItem>
            </SubMenu>

	    <SubMenu
              title="Dixon IoT Lab Monitoring"
              icon={<ManageSearchIcon />}
              style={{
                color: colors.grey[100],
              }}
            >
              <MenuItem>
                <Link to="/#">Lab Overview</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Employee Tracking</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Equipment Tracking</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Project Tracking</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Lab Expenditure</Link>
              </MenuItem>
              <MenuItem>
                <Link to="/#">Safety & Security</Link>
              </MenuItem>
            </SubMenu>





            <Typography
              variant="h6"
              color={colors.grey[300]}
              sx={{ m: "15px 0 5px 20px" }}
            >
              Function
            </Typography>
            <Item
              title="Settings"
              to="/settings"
              icon={<SettingsIcon />}
              selected={selected}
              setSelected={setSelected}
            />
          </Box>
        </Menu>
      </ProSidebar>
    </Box>
  );
};

export default Sidebar;
