
from django.http import JsonResponse
from .services import (
    get_teradata_engine,
    get_metadata,
    get_partition_id,
    threshold_sup_10450,
    threshold_sup_12000,
    threshold_sup_5000,
    discrete_sup_10,
    discrete_sup_20,
    mcrterrfm_check,
    limit_check,
    status_check,
    large_pump,
    small_pump,
    mterrstafm_check,
)

# Initialize the Teradata engine once at the app's startup.
td_engine = get_teradata_engine()

def _teradata_query_api(request, query_func):
    """
    Helper function to process a generic Teradata query request.
    It extracts parameters and calls the provided service function.
    """
    if td_engine is None:
        return JsonResponse({'error': 'Teradata connection is not available.'}, status=500)

    partition_id = request.GET.get('partition_id')
    triple_subject = request.GET.get('triple_subject')

    if not all([partition_id, triple_subject]):
        return JsonResponse({'error': 'Missing required parameters: partition_id and triple_subject.'}, status=400)

    try:
        with td_engine.connect() as conn:
            result = query_func(conn, partition_id, triple_subject)
            return JsonResponse({'result': result})
    except Exception as e:
        return JsonResponse({'error': f'An error occurred: {e}'}, status=500)


def threshold_sup_10450_api(request):
    """API endpoint for the threshold_sup_10450 query."""
    return _teradata_query_api(request, threshold_sup_10450)

def threshold_sup_12000_api(request):
    """API endpoint for the threshold_sup_12000 query."""
    return _teradata_query_api(request, threshold_sup_12000)

def threshold_sup_5000_api(request):
    """API endpoint for the threshold_sup_5000 query."""
    return _teradata_query_api(request, threshold_sup_5000)

def discrete_sup_10_api(request):
    """API endpoint for the discrete_sup_10 query."""
    return _teradata_query_api(request, discrete_sup_10)

def discrete_sup_20_api(request):
    """API endpoint for the discrete_sup_20 query."""
    return _teradata_query_api(request, discrete_sup_20)

def mcrterrfm_check_api(request):
    """API endpoint for the mcrterrfm_check query."""
    return _teradata_query_api(request, mcrterrfm_check)

def limit_check_api(request):
    """API endpoint for the limit_check query."""
    return _teradata_query_api(request, limit_check)

def status_check_api(request):
    """API endpoint for the status_check query."""
    return _teradata_query_api(request, status_check)

def large_pump_api(request):
    """API endpoint for the large_pump query."""
    return _teradata_query_api(request, large_pump)

def small_pump_api(request):
    """API endpoint for the small_pump query."""
    return _teradata_query_api(request, small_pump)

def mterrstafm_check_api(request):
    """API endpoint for the mterrstafm_check query."""
    return _teradata_query_api(request, mterrstafm_check)
    
def get_serial_numbers_api(request):
    """
    API endpoint to fetch all unique serial numbers from the metadata table.
    """
    if td_engine is None:
        return JsonResponse({'error': 'Teradata connection is not available.'}, status=500)

    try:
        df_metadata = get_metadata(td_engine)
        if df_metadata.empty:
            return JsonResponse({'serial_numbers': []})

        serial_numbers = sorted(df_metadata["serial_number"].fillna('NaN').unique().tolist())
        return JsonResponse({'serial_numbers': serial_numbers})
    except Exception as e:
        return JsonResponse({'error': f'An error occurred: {e}'}, status=500)


def get_job_numbers_api(request, serial_number):
    """
    API endpoint to fetch all unique job numbers for a given serial number.
    """
    if td_engine is None:
        return JsonResponse({'error': 'Teradata connection is not available.'}, status=500)

    try:
        df_metadata = get_metadata(td_engine)
        df_filtered = df_metadata[df_metadata["serial_number"].astype(str) == serial_number]
        
        if df_filtered.empty:
            return JsonResponse({'job_numbers': []})

        job_numbers = sorted(df_filtered["job_number"].fillna('NaN').unique().tolist())
        return JsonResponse({'job_numbers': job_numbers})
    except Exception as e:
        return JsonResponse({'error': f'An error occurred: {e}'}, status=500)


def get_job_starts_api(request, serial_number, job_number):
    """
    API endpoint to fetch all unique job starts for a given serial number and job number.
    """
    # Check if the Teradata engine is available
    if td_engine is None:
        return JsonResponse({'error': 'Teradata connection is not available.'}, status=500)

    try:
        # Load the metadata dataframe. Note: a more performant approach would be to
        # use a direct SQL query instead of loading the entire table into memory.
        df_metadata = get_metadata(td_engine)

        # Filter the DataFrame based on both serial_number and job_number
        df_filtered = df_metadata[
            (df_metadata["serial_number"].astype(str) == serial_number) &
            (df_metadata["job_number"].astype(str) == job_number)
        ]

        # If no matching data is found, return an empty list
        if df_filtered.empty:
            return JsonResponse({'job_starts': []})

        # Get unique job start values, handle NaN, and sort them
        job_starts = sorted(df_filtered["job_start"].fillna('NaN').astype(str).unique().tolist())

        # Return the list of job starts as a JSON response
        return JsonResponse({'job_starts': job_starts})

    except Exception as e:
        # Catch any unexpected errors and return a 500 status code
        return JsonResponse({'error': f'An error occurred: {e}'}, status=500)
'''def get_job_starts_api(request,serial_number,job_number):
    """
    API endpoint to fetch all unique job starts for a given job number.
    """
    if td_engine is None:
        return JsonResponse({'error': 'Teradata connection is not available.'}, status=500)

    try:
        df_metadata = get_metadata(td_engine)
        df_filtered = df_metadata[df_metadata["job_number"].astype(str) == job_number]

        if df_filtered.empty:
            return JsonResponse({'job_starts': []})

        job_starts = sorted(df_filtered["job_start"].fillna('NaN').astype(str).unique().tolist())
        return JsonResponse({'job_starts': job_starts})
    except Exception as e:
        return JsonResponse({'error': f'An error occurred: {e}'}, status=500)'''

def get_partition_id_api(request, serial_number, job_number, job_start):
    """
    API endpoint to get the partition ID for a specific serial number, job number, and job start.
    """
    if td_engine is None:
        return JsonResponse({'error': 'Teradata connection is not available.'}, status=500)

    try:
        partition_id_result = get_partition_id(td_engine, serial_number, job_number, job_start)
        if partition_id_result:
            return JsonResponse({'partition_id': int(partition_id_result)})
        else:
            return JsonResponse({'error': 'Partition ID not found for the given parameters.'}, status=404)
    except Exception as e:
        return JsonResponse({'error': f'An error occurred: {e}'}, status=500)
