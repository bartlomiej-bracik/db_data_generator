
import './App.css'
import Button from '@mui/material/Button'
import ResponsiveAppBar from "./UpBar";

import TextField from '@mui/material/TextField'

import FormControlLabel from '@mui/material/FormControlLabel'
import Switch from '@mui/material/Switch'
import FormGroup from '@mui/material/FormGroup'
import Card from '@mui/material/Card';
import Box from '@mui/material/Box';



function App() {
 

  return (
    <>
    <ResponsiveAppBar/>
    <h1>Generator tabel baz danych</h1>
    <Box 
    sx ={{
      display: 'flex',
      justifyContent: 'center', 
      alignItems: 'center'
    }}
    >
    <Card
      sx={{ 
      width: {
      xs: '100%',  // Na telefonach karta zajmie całą szerokość
      sm: 300,     // Od tabletów wzwyż będzie miała 300px
      md: 400      // Od komputerów wzwyż będzie miała 400px
 
    } }}
    >
        <FormGroup>
      <TextField id="db_address" label="DB Addres" variant="standard" />
      <TextField id="db_port" label="DB Port" variant="standard" />
      <TextField id="db_name" label="DB Name" variant="standard" />
      <TextField id="db_table_name" label="Table Name" variant="standard" />
      


      <FormControlLabel id="sw_name" control={<Switch defaultChecked />} label="Name" />
      <FormControlLabel id="sw_email"  control={<Switch />} label="Email" />
      <FormControlLabel id="sw_address"  control={<Switch />} label="Address" />
      <FormControlLabel id="sw_phon_num"  control={<Switch />} label="Phone number" />
      <FormControlLabel id="sw_job"  control={<Switch />} label="Job" />

    </FormGroup>
    
      <Button variant="text">Generuj </Button>
    

    </Card>
    
    </Box>


    </>
  )
}

export default App
