//import * as React from 'react';
import AppBar from '@mui/material/AppBar';

import Toolbar from '@mui/material/Toolbar';

import Typography from '@mui/material/Typography';
import CustomizedDialogs from "./CustomizedDialogs"
import Container from '@mui/material/Container';
import Box from '@mui/material/Box';




import AdbIcon from '@mui/icons-material/Adb';


function ResponsiveAppBar() {
  
 




  return (
    <AppBar position="static">
      <Container maxWidth="xl">
        <Toolbar disableGutters>
          <AdbIcon sx={{ display: { xs: 'none', md: 'flex' }, mr: 1 }} />
          <Typography
            variant="h6"
            noWrap
            component="a"
            href="#app-bar-with-responsive-menu"
            sx={{
              mr: 2,
              display: { xs: 'none', md: 'flex' },
              fontFamily: 'monospace',
              fontWeight: 700,
              letterSpacing: '.3rem',
              color: 'inherit',
              textDecoration: 'none',
            }}
          >
            Generator tabeli baz danych
          </Typography>

          <Box >
            <CustomizedDialogs/>
          
            </Box>
              

        </Toolbar>
      </Container>
    </AppBar>
  );
}
export default ResponsiveAppBar;
